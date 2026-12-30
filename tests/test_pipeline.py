from ml.data_pipeline import clean_data
def test_clean_data():
 d=clean_data(); assert len(d)>100 and d.yield_tonnes_ha.notna().all()
