import schedule,time
from src.etl_pipeline import run_etl
schedule.every(1).hours.do(run_etl)
while True:
 schedule.run_pending(); time.sleep(60)