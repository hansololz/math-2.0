"""Recount all disjoint complete ranges outside the continuous prefix.
Input: paired summaries. This verifies the coverage and composite counts,
not the recurrence, for which a full replay is required.
"""
import json
from math import isqrt
from pathlib import Path
from sys import argv

HERE=Path(__file__).resolve().parent
B=100000


def main(current,extra_prime=False,extension=0,latest=False):
    ranges=[]
    blocks={}
    added=0
    files=['bridge-records','mixed59-records','fifth-records',
           'pair101-records','singleton-1','singleton-2','outer-records']
    end_prefix=14582
    overlap=0
    if current:
        from archive_summary import prime_counts,records
        continuation=records('continuation')
        end_prefix=int(continuation[-1]['end'])//B
        assert 15000<=end_prefix<=21475 and len(continuation)==end_prefix-10740
        extra=['shared-23','shared-43','adjacent-2510','adjacent-2124']
        if extra_prime:
            extra.append('shared-2322')
        extra.extend(['adjacent-2956','adjacent-3017','adjacent-3024'][:extension])
        if extension==4:
            extra.extend(['adjacent-2514','adjacent-2515'])
        if latest:
            assert extra_prime and extension==4
            for name in ['shared-3574','adjacent-3586','adjacent-2348','adjacent-2661',
                         'adjacent-3209','adjacent-3263','adjacent-3667','adjacent-2465','adjacent-2473']:
                path=HERE/(name+'.json')
                if path.exists():
                    data=json.loads(path.read_text())
                    start=(data['meeting']+B-2)//B
                    first,end=data['blocks'][0][0],data['blocks'][-1][0]+1
                    if name.startswith('adjacent-'):
                        assert data['meeting']==first*B+1
                    assert first<=start<end and start>=end_prefix
                    added+=end-start
                    extra.append(name)
                    print('Including',name,start,end)
        files.extend(extra)
    for stem in files:
        doc=json.loads((HERE/(stem+'.json')).read_text())
        rows=doc['blocks']
        start=(doc['meeting']+B-2)//B
        end=rows[-1][0]+1
        assert start<end
        assert [r[0] for r in rows if r[0]>=start]==list(range(start,end))
        for r in rows:
            i=r[0]
            if i<start:
                continue
            assert i not in blocks and i>=14582
            assert r[3:5]==r[5:7] and int(r[9],16)>1
            assert i*B<r[8]<=(i+1)*B
            if i<end_prefix:
                earlier=continuation[i-10740]
                assert stem in ('outer-records','mixed59-records','bridge-records',
                                'fifth-records','pair101-records','adjacent-2124')
                assert int(earlier['end'])==(i+1)*B
                assert r[3:5]==[earlier['sha256'],earlier['last']]
                assert int(earlier['primes'])==r[1] and int(earlier['bits'])==r[7]
                assert int(earlier['min_gap'])==int(r[9],16)
                assert int(earlier['min_index'])==r[8]
                overlap+=1
                continue
            blocks[i]=r
        if end>end_prefix:
            ranges.append((max(start,end_prefix),end))
    merged=[]
    for l,h in sorted(ranges):
        if merged and merged[-1][1]==l:
            l=merged.pop()[0]
        merged.append((l,h))
    if current:
        old=[(15251,15270),(16746,16755),(20431,21248),(21350,21475)]
        assert overlap==sum(max(0,min(end_prefix,r)-l) for l,r in old)
        assert len(blocks)+overlap==1392+346+203+155+297+(319 if extra_prime else 0)+(0,398,1014,1079,1135)[extension]+added
    else:
        assert len(merged)==6 and len(blocks)==1392
    root=isqrt(merged[-1][1]*B)
    primes=[p for p in range(2,root+1) if all(p%d for d in range(2,isqrt(p)+1))]
    total=0
    for start,end in merged:
        low=start*B+1
        high=end*B
        marked=bytearray(high-low+1)
        for p in primes:
            if p*p>high:
                break
            j=max(p*p-low,-low%p)
            if j<len(marked):
                marked[j::p]=bytes([1])*(1+(len(marked)-1-j)//p)
        for i in range(start,end):
            ix=(i-start)*B
            assert marked.count(0,ix,ix+B)==blocks[i][1]
            assert marked[blocks[i][8]-low]
        composites=marked.count(1)
        total+=composites
        print(low,high,composites,'min gap bits',min(int(blocks[i][9],16).bit_length()
              for i in range(start,end)))
    print('Steps',len(blocks)*B,'composites',total)
    if current:
        n=end_prefix*B
        comp=n-1-prime_counts(n)[0]
        print('Continuous',n,comp,'overlap',overlap*B)
        print('Union',n+len(blocks)*B,comp+total,'added since 15089 and 2712',comp+total-1692389922)
    else:
        assert total==132755882


if __name__=='__main__':
    assert __debug__
    if argv[1:]==['--latest']:
        main(True,True,4,True)
        raise SystemExit
    assert argv[1:] in ([],['--current'],['--current','--prime'],
                        ['--current','--prime','2956'],['--current','--prime','3017'],
                        ['--current','--prime','3024'],['--current','--prime','all'])
    main(bool(argv[1:]),'--prime' in argv,{'2956':1,'3017':2,'3024':3,'all':4}.get(argv[-1],0))
