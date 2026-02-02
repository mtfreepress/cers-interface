import json
from datetime import datetime

from models.cers_interface import Interface
from models.cleaners import CommitteeCleaner
from models.cleaners import CandidateCleaner

cers = Interface()
committee_cleaner = CommitteeCleaner()

YEAR = '2026'

# PACS
committees = cers.get_committees_with_spending(cycle=YEAR)
committees.export(f'raw/{YEAR}/committees')
committee_cleaner.clean(
    raw_directory=f'raw/{YEAR}/committees',
    out_path=f'cleaned/{YEAR}/committees', 
)

# # Log completion time
# with open('logs.json','w') as f:
#     json.dump({
#     'lastUpdateTime': str(datetime.now())
# }, f)
# print("Done")