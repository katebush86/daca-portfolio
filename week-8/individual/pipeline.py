from extract import get_data
# import pandas as pd
import sys
from transform import rfm
import logging
from load import save_to_csv

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

print(sys.argv[0])


sales_df = get_data("sales")
logger.info(sales_df.head())
#logger.info(customers_df.shape())

rfm(sys.argv[0])

save_to_csv(sales_df)