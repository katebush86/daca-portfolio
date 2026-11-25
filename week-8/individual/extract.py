import pandas as pd
from dotenv import load_dotenv
import os
from supabase import create_client

load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))


def get_data(table_name, date = None):
    try:
        data = []
        page_size = 1000
        page = 0
        while True:
            query = supabase.table(table_name).select("*")
            if date:
                query = query.lt("sale_date", date)
            response = query.range(page * page_size, (page + 1) * page_size - 1).execute()
            data.extend(response.data)
            if len(response.data) < page_size:
                break
            page += 1
        return pd.DataFrame(data)
    except Exception as e:
        print ("Exception occured", e)
        return pd.read_csv(f'datasets/{table_name}.csv')
