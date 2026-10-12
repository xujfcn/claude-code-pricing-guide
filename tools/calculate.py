"""Estimate a normalized, disjoint token ledger. Python 3.10+, no dependencies."""
import argparse,csv,json
from decimal import Decimal, InvalidOperation
from pathlib import Path
FIELDS=('uncached_input','output','cache_read','cache_write')
def amount(value):
    try:r=Decimal(str(value))
    except InvalidOperation:raise ValueError('Invalid numeric value')
    if not r.is_finite() or r<0:raise ValueError('Values must be finite and non-negative')
    return r
def calculate(rows,rates):
    if rates.get('currency')!='USD' or rates.get('unit')!='per_million_tokens':raise ValueError('Rates must be USD per million tokens')
    result=[];total=Decimal(0);actual_total=Decimal(0);has_all_actual=True;seen=set()
    for row in rows:
        if not row.get('request_id') or row['request_id'] in seen:raise ValueError('Request IDs must be present and unique')
        seen.add(row['request_id'])
        if row.get('status') not in ['success','failed']:raise ValueError('Status must be success or failed; failed attempts are not excluded')
        model=rates['models'].get(row['model'])
        if model is None:raise ValueError('Missing rate for model')
        subtotal=Decimal(0)
        for field in FIELDS:
            tokens=amount(row[field])
            if tokens!=tokens.to_integral_value():raise ValueError('Token counts must be integers')
            rate=model.get(field)
            if tokens and rate is None:raise ValueError('A used billing component has no verified rate: '+field)
            if rate is not None:subtotal+=tokens*amount(rate)/Decimal(1000000)
        # Explicit non-token items prevent silently ignoring tools or other metered fees.
        subtotal+=amount(row.get('other_usd','0') or '0');total+=subtotal
        actual=row.get('actual_usd','')
        if actual!='':actual=amount(actual);actual_total+=actual
        else:has_all_actual=False;actual=None
        result.append({'request_id':row['request_id'],'status':row['status'],'estimated_usd':str(subtotal),'actual_usd':str(actual)if actual is not None else None,'difference_usd':str(actual-subtotal)if actual is not None else None})
    return {'rate_date':rates['observed_at'],'group':rates['group'],'rates_kind':rates['kind'],'requests':result,'estimated_usd':str(total),'actual_usd':str(actual_total)if has_all_actual and result else None,'note':'Estimate, not an invoice. Include failed attempts; normalize cached tokens into disjoint buckets before using this calculator.'}
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('ledger',type=Path);p.add_argument('--rates',type=Path,required=True);a=p.parse_args()
    try:
        with a.ledger.open(encoding='utf-8-sig',newline='')as f:rows=list(csv.DictReader(f))
        print(json.dumps(calculate(rows,json.loads(a.rates.read_text(encoding='utf-8'))),indent=2));return 0
    except (ValueError,KeyError,OSError):print(json.dumps({'error':'Check ledger schema, unique request IDs, token counts and complete rates. No ledger values were printed.'}));return 1
if __name__=='__main__':raise SystemExit(main())
