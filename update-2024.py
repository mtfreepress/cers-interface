import json
from datetime import datetime

from models.cers_interface import Interface
from models.cleaners import CommitteeCleaner
from models.cleaners import CandidateCleaner

cers = Interface()
committee_cleaner = CommitteeCleaner()
candidate_cleaner = CandidateCleaner()

YEAR = '2024'

STATEWIDE_RACE_CODES = {
    # Manually from CERS
    'gov': '81',
    'sos': '193',
    'ag': '2',
    'opi': '245',
    'auditor': '244',
    'supcoClerk': '10',
}

STATE_DISTRICT_RACE_CODES = {
    'supcoChief': '246',
    'supco3': '249',
    'psc2': '188',
    'psc3': '189',
    'psc4': '190',
}

# PACS
committees = cers.get_committees_with_spending(cycle=YEAR)
committees.export(f'raw/{YEAR}/committees')
committee_cleaner.clean(
    raw_directory=f'raw/{YEAR}/committees',
    cache_directory=f'cache/{YEAR}/committees',
    out_path=f'cleaned/{YEAR}/committees',
    cycle=YEAR,
)

# Legislative candidates
legislative = cers.get_legislative_candidates(cycle=YEAR)
legislative.export(f'raw/{YEAR}/leg')
candidate_cleaner.clean(
    raw_directory=f'raw/{YEAR}/leg',
    cache_directory=f'cache/{YEAR}/leg',
    out_path=f'cleaned/{YEAR}/leg',
    cycle=YEAR,
)

# Statewide races
for key in STATEWIDE_RACE_CODES:
    code = STATEWIDE_RACE_CODES[key]
    candidates = cers.get_candidates_by_race(YEAR, code)
    candidates.export(f'raw/{YEAR}/{key}')
    candidate_cleaner.clean(
        raw_directory=f'raw/{YEAR}/{key}',
        cache_directory=f'cache/{YEAR}/{key}',
        out_path=f'cleaned/{YEAR}/{key}',
        cycle=YEAR,
    )
    
# State districts
for key in STATE_DISTRICT_RACE_CODES:
    code = STATE_DISTRICT_RACE_CODES[key]
    candidates = cers.get_candidates_by_race({YEAR}, code)
    candidates.export(f'raw/{YEAR}/{key}')
    candidate_cleaner.clean(
        raw_directory=f'raw/{YEAR}/{key}',
        cache_directory=f'cache/{YEAR}/{key}',
        out_path=f'cleaned/{YEAR}/{key}',
        cycle=YEAR,
    )

# Log completion time
with open('logs.json','w') as f:
    json.dump({
    'lastUpdateTime': str(datetime.now())
}, f)
print("Done")