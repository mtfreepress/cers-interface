import json
from datetime import datetime

from models.cers_interface import Interface
from models.cleaners import CommitteeCleaner
from models.cleaners import CandidateCleaner

cers = Interface()
committee_cleaner = CommitteeCleaner()
candidate_cleaner = CandidateCleaner()

YEAR = '2025'

# These RACE_CODES are the officeCode from CERS data payload
MAYOR_RACE_CODE = '185'
CITY_COUNCIL_CODE = '6' # Also includes city commission races

# # PACS
# committees = cers.get_committees_with_spending(cycle=YEAR)
# committees.export(f'raw/{YEAR}/committees')
# committee_cleaner.clean(
#     raw_directory=f'raw/{YEAR}/committees',
#     out_path=f'cleaned/{YEAR}/committees', 
# )

# Municipal candidates
candidates = cers.get_candidates_by_race(YEAR, MAYOR_RACE_CODE)
candidates.export(f'raw/{YEAR}/mayor')
candidate_cleaner.clean(
    raw_directory=f'raw/{YEAR}/mayor',
    cache_directory=f'cache/{YEAR}/mayor',
    out_path=f'cleaned/{YEAR}/mayor',
    cycle=YEAR,
)
candidates = cers.get_candidates_by_race(YEAR, CITY_COUNCIL_CODE)
candidates.export(f'raw/{YEAR}/city-council')
candidate_cleaner.clean(
    raw_directory=f'raw/{YEAR}/city-council',
    cache_directory=f'cache/{YEAR}/city-council',
    out_path=f'cleaned/{YEAR}/city-council',
    cycle=YEAR,
)

# Log completion time
with open('logs.json','w') as f:
    json.dump({
    'lastUpdateTime': str(datetime.now())
}, f)
print("Done")