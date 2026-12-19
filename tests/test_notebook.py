from testbook import testbook
import numpy as np

def test_values():
    with testbook('pandas.ipynb', execute=True) as tb:
        idx_peaks = tb.value('[int(x) for x in idx_peaks]')
        assert 10 <= len(idx_peaks) <= 25, f"len(idx_peaks)={len(idx_peaks)} of task 3.4 is not between 10 and 20"
        
        birth_year_second_row = tb.value('float(birth_year_second_row)')
        assert np.isclose(birth_year_second_row,1736), f"The extracted birth year in task 1.7 is incorrect"
