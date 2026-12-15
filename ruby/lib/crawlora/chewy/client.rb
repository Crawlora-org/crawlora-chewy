require "json"
require "net/http"
require "uri"

module Crawlora
  module Chewy
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"chewy-brands": {"bodyParam": null, "bodyRequired": false, "id": "chewy-brands", "method": "GET", "params": [{"description": "Page number, 1-based (default 1).", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Brands per page, 1 to 500 (default 100).", "in": "query", "name": "limit", "type": "integer", "x-example": 100}, {"description": "Return only the brand with this exact name, case-insensitive. Exact match, not a search.", "in": "query", "name": "name", "type": "string", "x-example": "ACANA"}], "path": "/chewy/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "name", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-categories": {"bodyParam": null, "bodyRequired": false, "id": "chewy-categories", "method": "GET", "params": [{"description": "Chewy category group id to expand, e.g. 332 for Dog Food. Omit for the full top-level department tree.", "in": "query", "name": "group_id", "type": "string", "x-example": "332"}, {"description": "How many levels of subcategories to expand, 1 to 3 (default 2)", "in": "query", "name": "depth", "type": "integer", "x-example": 2}], "path": "/chewy/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group_id", "type": "string"}, {"in": "query", "name": "depth", "type": "integer"}], "security": ["ApiKeyAuth"]}, "chewy-category": {"bodyParam": null, "bodyRequired": false, "id": "chewy-category", "method": "GET", "params": [{"description": "Chewy's numeric category id, e.g. \\", "in": "query", "name": "group_id", "required": true, "type": "string", "x-example": "294"}, {"description": "Page number, 36 products per page (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Sort order. One of byRelevance, byNewest, byPopularity, byLowestPrice, byHighestPrice, byRating, byRatingCount. Defaults to Chewy's own relevance ordering when omitted.", "enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string", "x-example": "byRating"}, {"collectionFormat": "csv", "description": "Repeatable, up to 10. Each value is \\", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "brand_facet:ACANA"}, {"description": "Also return the category's curated editorial content -- Chewy's own FAQ question/answer pairs, the rich category description, and the SEO page title/meta description. Costs no extra upstream call. Omitted entirely when false (the default).", "in": "query", "name": "include_content", "type": "boolean", "x-example": true}], "path": "/chewy/category", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "csv", "in": "query", "name": "filter", "type": "array"}, {"in": "query", "name": "include_content", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "chewy-facets": {"bodyParam": null, "bodyRequired": false, "id": "chewy-facets", "method": "GET", "params": [{"description": "Chewy's numeric category id, e.g. \\", "in": "query", "name": "group_id", "type": "string", "x-example": "294"}, {"description": "Free-text search keywords to return refinement options for, e.g. \\", "in": "query", "name": "q", "type": "string", "x-example": "salmon dog food"}, {"collectionFormat": "csv", "description": "Repeatable, up to 10. Each value is \\", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "brand_facet:ACANA"}], "path": "/chewy/facets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "group_id", "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"collectionFormat": "csv", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "chewy-gtin-lookup": {"bodyParam": null, "bodyRequired": false, "id": "chewy-gtin-lookup", "method": "GET", "params": [{"description": "Comma-separated GTIN/UPC barcodes, up to 20", "in": "query", "name": "gtins", "required": true, "type": "string", "x-example": "192268541316"}], "path": "/chewy/gtin-lookup", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "gtins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-inventory": {"bodyParam": null, "bodyRequired": false, "id": "chewy-inventory", "method": "GET", "params": [{"description": "Comma-separated Chewy part numbers, up to 20 per request, e.g. \\", "in": "query", "name": "part_numbers", "required": true, "type": "string", "x-example": "101143,52448"}], "path": "/chewy/inventory", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "part_numbers", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-item-attributes": {"bodyParam": null, "bodyRequired": false, "id": "chewy-item-attributes", "method": "GET", "params": [{"description": "Comma-separated Chewy part numbers, up to 20 per request, e.g. \\", "in": "query", "name": "part_numbers", "required": true, "type": "string", "x-example": "52448,101143"}, {"description": "Return only attributes in one group. One of DEFINING, STANDARD, EXTENDED, HIDDEN. Omit for every group.", "enum": ["DEFINING", "STANDARD", "EXTENDED", "HIDDEN"], "in": "query", "name": "group", "type": "string", "x-example": "STANDARD"}], "path": "/chewy/item-attributes", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "part_numbers", "required": true, "type": "string"}, {"enum": ["DEFINING", "STANDARD", "EXTENDED", "HIDDEN"], "in": "query", "name": "group", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-product": {"bodyParam": null, "bodyRequired": false, "id": "chewy-product", "method": "GET", "params": [{"description": "Numeric id from a chewy.com PDP URL", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "185468"}], "path": "/chewy/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-product-questions": {"bodyParam": null, "bodyRequired": false, "id": "chewy-product-questions", "method": "GET", "params": [{"description": "The numeric id from a chewy.com PDP URL, e.g. \\", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "767806"}, {"description": "Page number, 1-based (default 1).", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Questions per page, 1 to 50 (default 20).", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Answers to return per question, 1 to 20 (default 10). Each question also reports answers_total.", "in": "query", "name": "answer_limit", "type": "integer", "x-example": 10}], "path": "/chewy/product-questions", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "answer_limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "chewy-product-reviews": {"bodyParam": null, "bodyRequired": false, "id": "chewy-product-reviews", "method": "GET", "params": [{"description": "The numeric id from a chewy.com PDP URL, e.g. \\", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "767806"}, {"description": "Page number, 1-based (default 1).", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Reviews per page, 1 to 50 (default 20).", "in": "query", "name": "limit", "type": "integer", "x-example": 20}, {"description": "Sort order. One of MOST_RELEVANT, NEWEST, OLDEST, HIGHEST_RATING, LOWEST_RATING, PHOTOS. Defaults to Chewy's own ordering when omitted.", "enum": ["MOST_RELEVANT", "NEWEST", "OLDEST", "HIGHEST_RATING", "LOWEST_RATING", "PHOTOS"], "in": "query", "name": "sort", "type": "string", "x-example": "NEWEST"}, {"description": "Restrict to POSITIVE (4-5 star) or NEGATIVE (1-3 star) reviews. Omit for all.", "enum": ["POSITIVE", "NEGATIVE"], "in": "query", "name": "filter", "type": "string", "x-example": "POSITIVE"}], "path": "/chewy/product-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["MOST_RELEVANT", "NEWEST", "OLDEST", "HIGHEST_RATING", "LOWEST_RATING", "PHOTOS"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["POSITIVE", "NEGATIVE"], "in": "query", "name": "filter", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-products": {"bodyParam": null, "bodyRequired": false, "id": "chewy-products", "method": "GET", "params": [{"description": "Comma-separated Chewy part numbers, up to 20", "in": "query", "name": "part_numbers", "required": true, "type": "string", "x-example": "52448,767758"}], "path": "/chewy/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "part_numbers", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-search": {"bodyParam": null, "bodyRequired": false, "id": "chewy-search", "method": "GET", "params": [{"description": "Free-text search keywords", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "salmon dog food"}, {"description": "Page number, 36 products per page (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Sort order. One of byRelevance, byNewest, byPopularity, byLowestPrice, byHighestPrice, byRating, byRatingCount. Defaults to Chewy's own relevance ordering when omitted.", "enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string", "x-example": "byRating"}, {"collectionFormat": "csv", "description": "Repeatable, up to 10. Each value is \\", "in": "query", "items": {"type": "string"}, "name": "filter", "type": "array", "x-example": "brand_facet:ACANA"}], "path": "/chewy/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"enum": ["byRelevance", "byNewest", "byPopularity", "byLowestPrice", "byHighestPrice", "byRating", "byRatingCount"], "in": "query", "name": "sort", "type": "string"}, {"collectionFormat": "csv", "in": "query", "name": "filter", "type": "array"}], "security": ["ApiKeyAuth"]}, "chewy-suggest": {"bodyParam": null, "bodyRequired": false, "id": "chewy-suggest", "method": "GET", "params": [{"description": "Partial search text, e.g. \\", "in": "query", "name": "term", "type": "string", "x-example": "salmon dog"}], "path": "/chewy/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "term", "type": "string"}], "security": ["ApiKeyAuth"]}, "chewy-variants": {"bodyParam": null, "bodyRequired": false, "id": "chewy-variants", "method": "GET", "params": [{"description": "The numeric id from a chewy.com PDP URL, e.g. \\", "in": "query", "name": "id", "required": true, "type": "string", "x-example": "185468"}], "path": "/chewy/variants", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["chewy-brands", "chewy-categories", "chewy-category", "chewy-facets", "chewy-gtin-lookup", "chewy-inventory", "chewy-item-attributes", "chewy-product", "chewy-product-questions", "chewy-product-reviews", "chewy-products", "chewy-search", "chewy-suggest", "chewy-variants"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-chewy-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('brands') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-brands', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-categories', params, response_type: response_type)
      end
      define_method('category') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-category', params, response_type: response_type)
      end
      define_method('facets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-facets', params, response_type: response_type)
      end
      define_method('gtin_lookup') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-gtin-lookup', params, response_type: response_type)
      end
      define_method('inventory') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-inventory', params, response_type: response_type)
      end
      define_method('item_attributes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-item-attributes', params, response_type: response_type)
      end
      define_method('product') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-product', params, response_type: response_type)
      end
      define_method('product_questions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-product-questions', params, response_type: response_type)
      end
      define_method('product_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-product-reviews', params, response_type: response_type)
      end
      define_method('products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-products', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-search', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-suggest', params, response_type: response_type)
      end
      define_method('variants') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('chewy-variants', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
