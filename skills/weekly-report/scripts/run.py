"""Compare consecutive weekly lead cohorts. Uses aggregate CSV rows only."""
import argparse
import csv
import re
from datetime import date
from fractions import Fraction
from pathlib import Path


def report(source, through, zone):
    if not re.fullmatch(r'[A-Za-z0-9_+:/.-]{1,60}', zone):
        raise ValueError('Supply a common time zone label such as UTC')
    reader = csv.reader(source, strict=True)
    if next(reader, None) != ['date', 'leads', 'booked']:
        raise ValueError('Expected the header date,leads,booked')
    rows = []
    for i, fields in enumerate(reader, 2):
        if len(fields) != 3 or not all(re.fullmatch(r'[0-9]{1,12}', cell) for cell in fields[1:]):
            raise ValueError(f'Row {i}: enter a date and two nonnegative whole counts')
        day = date.fromisoformat(fields[0])
        leads, booked = map(int, fields[1:])
        if booked > leads:
            raise ValueError(f'Row {i}: booked exceeds leads. Count each lead once.')
        if rows and (day - rows[-1][0]).days != 1:
            raise ValueError(f'Row {i}: dates must be consecutive, unique and ascending')
        rows.append((day, leads, booked))
    if len(rows) != 14:
        raise ValueError('Provide exactly 14 daily records')
    if (through - rows[-1][0]).days < 6:
        raise ValueError('Wait for the final seven-day booking window to close')

    lines = ['# Weekly lead report', '', f'Time zone: {zone}. Data through {through}.',
             'Bookings count unique leads booking on day 1 through day 7.', '',
             '| Acquisition dates | Leads | Booked | Booking rate |',
             '| --- | ---: | ---: | ---: |']
    totals = []
    for week in [rows[:7], rows[7:]]:
        leads = sum(row[1] for row in week)
        booked = sum(row[2] for row in week)
        rate = Fraction(booked, leads) if leads else None
        display = f'{float(rate):.2%}' if rate is not None else 'N/A'
        lines.append(f'| {week[0][0]} to {week[-1][0]} | {leads} | {booked} | {display} |')
        totals.append((leads, booked, rate))
    (a,b,r), (c,d,s) = totals
    lines.extend(['', '## Changes', '', f'- Leads: {c-a:+d}', f'- Bookings: {d-b:+d}'])
    if r is None or s is None:
        lines.append('- Rate change: N/A (one or both weeks had no leads)')
    else:
        delta = float((s-r)*100)
        lines.append(f'- Rate change: {delta:+.2f} percentage points')
    lines.extend(['', '## Follow-up', '',
                  'Check lead sources and missing records before attributing a change. '
                  'Repeat the comparison with the next fully observed cohort.'])
    return '\n'.join(lines)+'\n'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv', type=Path)
    p.add_argument('--through', required=True, type=date.fromisoformat)
    p.add_argument('--zone', required=True)
    p.add_argument('-o','--output',type=Path)
    args = p.parse_args()
    try:
        with args.csv.open(encoding='utf-8-sig',newline='') as f:
            text = report(f, args.through, args.zone)
        if args.output:
            with args.output.open('x', encoding='utf-8') as out:
                out.write(text)
        else:
            print(text,end='')
    except (ValueError, OSError, csv.Error) as error:
        p.error(str(error))


if __name__ == '__main__':
    main()
