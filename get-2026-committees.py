from models.cers_interface import Interface
from models.cleaners import CommitteeCleaner

cers = Interface()
committee_cleaner = CommitteeCleaner()

YEAR = '2026'
RESUME_FROM_CACHE = True

# PACS
# committees = cers.get_committees_with_spending(
#     cycle=YEAR,
#     resumeFromCache=RESUME_FROM_CACHE,
# )
# committees.export(f'raw/{YEAR}/committees')
committee_cleaner.clean(
    raw_directory=f'raw/{YEAR}/committees',
    cache_directory=f'cache/{YEAR}/committees',
    out_path=f'cleaned/{YEAR}/committees',
    cycle=YEAR,
)

# # Log completion time
# with open('logs.json','w') as f:
#     json.dump({
#     'lastUpdateTime': str(datetime.now())
# }, f)
# print("Done")