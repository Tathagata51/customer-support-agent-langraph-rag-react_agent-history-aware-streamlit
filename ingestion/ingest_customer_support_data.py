import os
import asyncio
from dotenv import load_dotenv
from customer_support_agent.util.util import vector_database, text_splitter
load_dotenv()

batch_size=3


def load_customer_support_data():
    with open("customer_support_data.txt","r") as f:
        data_for_ingestion=f.read()
    return data_for_ingestion

async def ingest_batch(data):
    try:
        await asyncio.to_thread(vector_database.add_texts, data)
        print(f"Successfully ingested batch of {len(data)} documents")
    except:
        print("FAIL")

async def process_and_ingest(data_for_ingestion):
    data_for_ingestion = [data_for_ingestion[i:i + batch_size] for i in range(0, len(data_for_ingestion), batch_size)]
    batches=[ingest_batch(batch) for batch in data_for_ingestion]
    await asyncio.gather(*batches,return_exceptions=True)


if __name__=="__main__":
    print("Hello")
    data_for_ingestion=load_customer_support_data()
    data_for_ingestion=text_splitter.split_text(data_for_ingestion)
    asyncio.run(process_and_ingest(data_for_ingestion))




