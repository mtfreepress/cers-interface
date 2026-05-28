import pandas as pd
import json
import glob
import os
from datetime import datetime

CONTRIBUTION_TYPE = {
    1: 'Personal contributions',
    2: 'Unitemized contributions',
    3: 'Loans',
    4: 'Fundraisers & misc',
    5: 'PAC contributions',
    6: 'Political party contributions',
    7: 'Incidental committee contributions',
    8: 'Other political committee contributions',
    9: 'Individual contributions',
}

# Campaign cycle start dates (Q4 of previous year)
CYCLE_START_DATES = {
    '2024': '2023-10-01',
    '2025': '2024-10-01',
    '2026': '2025-10-01',
}

def open_json(path):
    with open(path) as f:
        return json.load(f)

class CommitteeCleaner:
    def __init__(self):
        return
        
    def clean(self,
               out_path=os.path.join('cleaned', 'committees'),
               raw_directory=os.path.join('raw', 'committees'),
               cache_directory=os.path.join('cache', 'committees'),
               cycle='2026'
            ):
        """
        Clean committee data. Prefers reading from cache with subdirectories,
        falls back to raw directory. Filters by campaign cycle date range.
        """
        # Determine which directory to read from (prefer cache if available)
        if os.path.isdir(cache_directory) and len(glob.glob(os.path.join(cache_directory, '*/*-summary.json'))) > 0:
            print(f"Reading from cache directory: {cache_directory}")
            summary_paths = glob.glob(os.path.join(cache_directory, '*/*-summary.json'))
            contribution_paths = glob.glob(os.path.join(cache_directory, '*/*-contributions-itemized.json'))
            expenditure_paths = glob.glob(os.path.join(cache_directory, '*/*-expenditures-itemized.json'))
        else:
            print(f"Reading from raw directory: {raw_directory}")
            summary_paths = glob.glob(os.path.join(raw_directory, '*-summary.json'))
            contribution_paths = glob.glob(os.path.join(raw_directory, '*-contributions-itemized.json'))
            expenditure_paths = glob.glob(os.path.join(raw_directory, '*-expenditures-itemized.json'))
        
        print(f"Found {len(summary_paths)} summaries, {len(contribution_paths)} contributions, {len(expenditure_paths)} expenditures")
        
        # Get cycle start date for filtering
        cycle_start_date = CYCLE_START_DATES.get(cycle, f'{int(cycle) - 1}-10-01')
        cycle_start_date = pd.to_datetime(cycle_start_date)
        print(f"Filtering for cycle {cycle} (start date: {cycle_start_date.date()})")
        
        summaries = []
        for file in summary_paths:
            summary = open_json(file)
            summary['committeeName'] = summary['committeeName'].strip()
            summaries.append(dict(summary))

        contributions = pd.DataFrame()
        for file in contribution_paths:
            dfi = pd.read_json(file, orient='records')
            if len(dfi) > 0:
                contributions = pd.concat([contributions, dfi])

        if len(contributions) > 0:
            contributions = contributions.copy()  # Avoid SettingWithCopyWarning
            contributions['Committee'] = contributions['Committee'].str.strip()
            # Parse date and filter by cycle (use 'Date Paid' for committees)
            date_col = 'Date Paid' if 'Date Paid' in contributions.columns else 'Date Received'
            contributions.loc[:, date_col] = pd.to_datetime(
                contributions[date_col], errors='coerce')
            contributions = contributions[contributions[date_col] >= cycle_start_date]
            contributions.loc[:, 'type'] = contributions['Contribution Type'].replace(
                CONTRIBUTION_TYPE)
            print(f"Contributions filtered to {len(contributions)} rows for cycle {cycle}")

        expenditures = pd.DataFrame()
        for file in expenditure_paths:
            dfi = pd.read_json(file, orient='records')
            if len(dfi) > 0:
                expenditures = pd.concat([expenditures, dfi])

        if len(expenditures) > 0:
            expenditures = expenditures.copy()  # Avoid SettingWithCopyWarning
            expenditures['Committee'] = expenditures['Committee'].str.strip()
            # Parse date and filter by cycle
            expenditures.loc[:, 'Date Paid'] = pd.to_datetime(
                expenditures['Date Paid'], errors='coerce')
            expenditures = expenditures[expenditures['Date Paid'] >= cycle_start_date]
            print(f"Expenditures filtered to {len(expenditures)} rows for cycle {cycle}")

        # Write out
        if not os.path.exists(out_path):
            os.makedirs(out_path)
        contributions.to_csv(os.path.join(
            out_path, 'contributions.csv'), index=False)
        expenditures.to_csv(os.path.join(
            out_path, 'expenditures.csv'), index=False)
        with open(os.path.join(out_path, 'summary.json'), 'w') as f:
            f.write(json.dumps(summaries))
        print(f'Cleaned data written to {out_path}')

class CandidateCleaner:
    def __init__(self):
        return
        
    def clean(self,
               out_path=os.path.join('cleaned', 'candidates'),
               raw_directory=os.path.join('raw', 'candidates'),
               cache_directory=os.path.join('cache', 'candidates'),
               cycle='2026'
            ):
        """
        Clean candidate data. Prefers reading from cache with subdirectories,
        falls back to raw directory. Filters by campaign cycle date range.
        """
        # Determine which directory to read from (prefer cache if available)
        if os.path.isdir(cache_directory) and len(glob.glob(os.path.join(cache_directory, '*/*-summary.json'))) > 0:
            print(f"Reading from cache directory: {cache_directory}")
            summary_paths = glob.glob(os.path.join(cache_directory, '*/*-summary.json'))
            contribution_paths = glob.glob(os.path.join(cache_directory, '*/*-contributions-itemized.json'))
            expenditure_paths = glob.glob(os.path.join(cache_directory, '*/*-expenditures-itemized.json'))
        else:
            print(f"Reading from raw directory: {raw_directory}")
            summary_paths = glob.glob(os.path.join(raw_directory, '*-summary.json'))
            contribution_paths = glob.glob(os.path.join(raw_directory, '*-contributions-itemized.json'))
            expenditure_paths = glob.glob(os.path.join(raw_directory, '*-expenditures-itemized.json'))
        
        print(f"Found {len(summary_paths)} summaries, {len(contribution_paths)} contributions, {len(expenditure_paths)} expenditures")
        
        # Get cycle start date for filtering
        cycle_start_date = CYCLE_START_DATES.get(cycle, f'{int(cycle) - 1}-10-01')
        cycle_start_date = pd.to_datetime(cycle_start_date)
        print(f"Filtering for cycle {cycle} (start date: {cycle_start_date.date()})")
        
        summaries = []
        for file in summary_paths:
            summary = open_json(file)
            summary['candidateName'] = summary['candidateName'].strip()
            summaries.append(dict(summary))

        contributions = pd.DataFrame()
        for file in contribution_paths:
            dfi = pd.read_json(file, orient='records')
            if len(dfi) > 0:
                contributions = pd.concat([contributions, dfi])

        if len(contributions) > 0:
            contributions = contributions.copy()  # Avoid SettingWithCopyWarning
            contributions['Candidate'] = contributions['Candidate'].str.strip()
            # Parse date and filter by cycle (use 'Date Paid' for candidates if available)
            date_col = 'Date Paid' if 'Date Paid' in contributions.columns else 'Date Received'
            contributions.loc[:, date_col] = pd.to_datetime(
                contributions[date_col], errors='coerce')
            contributions = contributions[contributions[date_col] >= cycle_start_date]
            contributions.loc[:, 'type'] = contributions['Contribution Type'].replace(
                CONTRIBUTION_TYPE)
            print(f"Contributions filtered to {len(contributions)} rows for cycle {cycle}")

        expenditures = pd.DataFrame()
        for file in expenditure_paths:
            dfi = pd.read_json(file, orient='records')
            if len(dfi) > 0:
                expenditures = pd.concat([expenditures, dfi])

        if len(expenditures) > 0:
            expenditures = expenditures.copy()  # Avoid SettingWithCopyWarning
            expenditures['Candidate'] = expenditures['Candidate'].str.strip()
            # Parse date and filter by cycle
            expenditures.loc[:, 'Date Paid'] = pd.to_datetime(
                expenditures['Date Paid'], errors='coerce')
            expenditures = expenditures[expenditures['Date Paid'] >= cycle_start_date]
            print(f"Expenditures filtered to {len(expenditures)} rows for cycle {cycle}")

        # Write out
        if not os.path.exists(out_path):
            os.makedirs(out_path)
        contributions.to_csv(os.path.join(
            out_path, 'contributions.csv'), index=False)
        expenditures.to_csv(os.path.join(
            out_path, 'expenditures.csv'), index=False)
        with open(os.path.join(out_path, 'summary.json'), 'w') as f:
            f.write(json.dumps(summaries))
        print(f'Cleaned data written to {out_path}')

