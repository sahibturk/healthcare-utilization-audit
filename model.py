from sklearn.linear_model import PoissonRegressor
import pandas as pd
from data import source

FEATURES = ['chronic', 'health', 'adl']


def audit(d):
    if d.rownames.duplicated().any() or d.visits.min() < 0 or d.isna().any().any():
        raise ValueError('Check sample integrity')
    results = []
    for region in sorted(d.region.unique()):
        train, test = d[d.region != region], d[d.region == region]
        x = pd.get_dummies(train[FEATURES], dtype=float)
        y = pd.get_dummies(test[FEATURES], dtype=float).reindex(columns=x.columns, fill_value=0)
        pred = PoissonRegressor(alpha=.01).fit(x, train.visits).predict(y)
        results.append(pd.DataFrame(dict(region=region, actual=test.visits, health=test.health,
                                         estimate=pred, baseline=train.visits.mean())))
    return pd.concat(results).assign(error=lambda x:x.estimate-x.actual,
                                     naive=lambda x:x.baseline-x.actual)


def run():
    rows = audit(source())
    def summarize(key):
        return rows.groupby(key).agg(records=('actual','size'), observed=('actual','sum'),
            predicted=('estimate','sum'), bias=('error','mean'),
            model_mae=('error',lambda x:x.abs().mean()), pooled_mae=('naive',lambda x:x.abs().mean()))
    summarize('health').to_csv('subgroups.csv', float_format='%.4f')
    return summarize('region')
