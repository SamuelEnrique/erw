"""Chain 980 part A: when the morning climb comes, on Christmas and on ordinary days, two independent ways.
half():  the local time at which demand is half way from the night's low (before 7 am) to the morning's high (to noon).
shift(): the slide, in minutes, that best lays the ordinary curve of 3 to 11 am over the day's, any level and height allowed.
"""
import numpy as np
def half(v, p=0.5):
    i = v[:7].argmin(); j = i + v[i:13].argmax(); h = v[i] + p * (v[j] - v[i])
    for k in range(i, j):
        if v[k] < h <= v[k + 1]: return 60 * (k + (h - v[k]) / (v[k + 1] - v[k]))
    return np.nan
def shift(c, n):
    h = np.arange(24); t = np.arange(3, 11); best = (9e99, np.nan); y = c[t]
    for sh in np.arange(-2, 5.01, 1 / 12):
        A = np.c_[np.interp(t - sh, h, n), np.ones(len(t))]; b = np.linalg.lstsq(A, y, rcond=None)[0]
        if b[0] > 0:
            e = ((A @ b - y) ** 2).sum()
            if e < best[0]: best = (e, sh)
    return best[1] * 60
