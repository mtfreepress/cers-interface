import json
from datetime import datetime

from models.cers_interface import Interface
# from models.cleaners import CommitteeCleaner
from models.cleaners import CandidateCleaner

cers = Interface()
# committee_cleaner = CommitteeCleaner()
candidate_cleaner = CandidateCleaner()

YEAR = '2026'

# Legislative candidates
legislative = cers.get_legislative_candidates(cycle=YEAR)
legislative.export(f'raw/{YEAR}/leg')
candidate_cleaner.clean(
    raw_directory=f'raw/{YEAR}/leg',
    out_path=f'cleaned/{YEAR}/leg', 
)

# Log completion time
with open('logs.json','w') as f:
    json.dump({
    'lastUpdateTime': str(datetime.now())
}, f)
print("Done")