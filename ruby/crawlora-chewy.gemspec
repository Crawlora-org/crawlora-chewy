require_relative "lib/crawlora/chewy/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-chewy"
  spec.version = Crawlora::Chewy::VERSION
  spec.summary = "Chewy API client for Crawlora (14 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Chewy API. Access pet product search and details, brands, categories, facets, inventory, variants, identifiers, reviews, and questions. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=chewy-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-chewy", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-chewy/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
