use crawlora_chewy::{ChewySearchParams, Client, ModelChewySearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .chewy
        .search(ChewySearchParams {
            q: Some("dog food".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelChewySearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
