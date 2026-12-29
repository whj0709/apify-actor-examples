"""Format local CSV exports as one n8n preview input. No network or third-party packages."""
import argparse
import csv
from datetime import date
import json
from pathlib import Path
import re
import sys

def read(paths, fields):
    rows = []
    for path in paths:
        with Path(path).open('r', encoding='utf-8-sig', newline='') as src:
            reader = csv.DictReader(src)
            if (not reader.fieldnames or len(set(reader.fieldnames)) != len(reader.fieldnames)
                    or set(reader.fieldnames) != set(fields)):
                raise ValueError('Use exactly these column names: ' + ','.join(fields))
            for record in reader:
                if any(k is None or v is None for k, v in record.items()):
                    raise ValueError('Column count mismatch')
                row = {k: v.strip() for k, v in record.items()}
                for k, v in row.items():
                    if k in ('priceMinor', 'updatedAt'):
                        continue
                    if k == 'currency' and not re.fullmatch('[A-Z]{3}', v):
                        raise ValueError('Use a three-letter currency code')
                    if k in ('supplier', 'sku', 'revision'):
                        if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]{0,39}', v) or '__' in v:
                            raise ValueError('Check supplier, SKU or revision')
                    if k in ('imageUrl','pdfUrl','url') and (v or k=='url'):
                        if not re.fullmatch(r'https://(?!localhost[./]|[0-9.]+/)(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}/[A-Za-z0-9_.~%/+()=-]*(?:\?v=[0-9]+)?', v) or len(v)>1800:
                            raise ValueError('Use authorized public HTTPS URLs and remove credentials')
                if 'priceMinor' in row:
                    if not re.fullmatch('[0-9]{1,15}', row['priceMinor']):
                        raise ValueError('Use nonnegative integers for priceMinor')
                    row['priceMinor'] = int(row['priceMinor'])
                if 'updatedAt' in row and date.fromisoformat(row['updatedAt']).isoformat()!=row['updatedAt']:
                    raise ValueError('Use YYYY-MM-DD dates')
                rows.append(row)
                if len(rows)>100:
                    raise ValueError('Split inputs into batches of up to 100 rows')
    if paths and not rows:
        raise ValueError('Empty file set')
    return rows

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('kind',choices=['suppliers','images','release'])
    parser.add_argument('files',nargs='+')
    parser.add_argument('--previous',help='One prior full CSV snapshot for suppliers or release')
    args=parser.parse_args()
    fields={'suppliers':'supplier sku currency priceMinor updatedAt imageUrl pdfUrl',
            'images':'sku url','release':'url revision updatedAt'}[args.kind].split()
    current=read(args.files,fields)
    if args.kind=='images':
        if args.previous:
            parser.error('Supply only the current photo list')
        batch={'live':False,'items':current}
    else:
        previous=read([args.previous],fields) if args.previous else []
        batch={'live':False,'current':current,'previous':previous}
    print(json.dumps(batch,indent=2))
if __name__=='__main__':
    try:
        main()
    except (OSError, ValueError, csv.Error) as exc:
        sys.exit('Check your input. '+str(exc))
