def summarize(statuses, amounts):
    by_status={}
    for status in statuses: by_status[status]=by_status.get(status,0)+1
    return len(statuses),by_status,sum(amounts)/len(amounts) if amounts else 0

def test_summary_counts():
    total,counts,avg=summarize(['approved','rejected','approved'],[100,200,300])
    assert total==3 and counts['approved']==2 and counts['rejected']==1 and avg==200

def test_empty_summary():
    assert summarize([],[])==(0,{},0)
