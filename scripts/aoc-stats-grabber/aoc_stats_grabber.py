import re
import matplotlib.pyplot as plt
import requests
from itertools import cycle, pairwise
from scipy import interpolate
import numpy as np


template = "https://adventofcode.com/{}/stats"
expr = r">\s*(\d*)\s*<span class=\"stats-both\">\s*(\d*)\s*</span>\s*<span class=\"stats-firstonly\">\s*(\d*)\s*</span>"
years = [str(year) for year in range(2018, 2026)]
stats = dict()


for year in years:
    url = template.format(year)
    res = requests.get(url, verify=False)
    if res.status_code != 200:
        raise Exception("Bad response {res.status_code} from {url}.")
    page = res.content.decode()
    stats[year] = [
        (int(total), int(firstonly))
        for _, total, firstonly in reversed(re.findall(expr, page))
    ]



# stats = {'2018': [(74174, 20663), (58411, 6982), (45020, 2502), (32941, 1191), (33564, 1325), (23337, 1047), (19385, 4291), (18961, 1073), (16540, 1205), (16944, 77), (15761, 1139), (13297, 1423), (11499, 783), (11660, 721), (6779, 330), (8990, 329), (6485, 39), (7910, 492), (6157, 1058), (5383, 165), (4899, 281), (4741, 1207), (4253, 2277), (4258, 111), (3610, 1685)], '2019': [(107225, 15065), (80677, 8744), (51860, 7286), (54142, 4616), (38003, 1806), (34954, 2028), (24325, 5976), (29475, 1210), (22634, 109), (18598, 3294), (17175, 208), (15349, 3771), (14303, 1831), (12057, 951), (10474, 385), (9011, 3783), (8402, 1950), (5187, 733), (7160, 751), (5382, 786), (5511, 348), (4548, 2734), (5320, 161), (5071, 1425), (3759, 1118)], '2020': [(176115, 14395), (147679, 5609), (122473, 4645), (100112, 13656), (95371, 2365), (89380, 3148), (68037, 6942), (68501, 5816), (66610, 1772), (52535, 12018), (47888, 5275), (46871, 3938), (37687, 11267), (36524, 4287), (37497, 2079), (32297, 4449), (28767, 828), (27851, 1932), (20477, 3666), (15858, 4932), (18954, 246), (18309, 3406), (16269, 2479), (17003, 1027), (13758, 4460)], '2021': [(218215, 28562), (194772, 8033), (137886, 38752), (106758, 6573), (93895, 4825), (92219, 7166), (90884, 2483), (70736, 12572), (66144, 10765), (67406, 1904), (60466, 340), (51038, 2112), (53126, 928), (47147, 7179), (39511, 3580), (33655, 1717), (33644, 1511), (25740, 185), (17229, 258), (23251, 379), (20258, 6500), (16078, 6060), (13612, 2192), (13157, 134), (11359, 6040)], '2022': [(217010, 8948), (181361, 8075), (155447, 7608), (142874, 2419), (121155, 2130), (118827, 1063), (84362, 1797), (77230, 5790), (55868, 8660), (52313, 3919), (25897, 8704), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)]}

cycol = cycle('bgrcmk')

plt.axis([1, 25, 0, 1])
for year in stats:
    color = next(cycol)
    series = [total for total, _ in stats[year] if total > 0]
    series = [x / series[0] for x in series]
    # series = [b / a for a, b in pairwise(series)]
    days = [i + 1 for i in range(len(series))]
    bspline_coeff = interpolate.make_interp_spline(days, series)
    x_final = np.linspace(1, len(series), 500)
    y_final = bspline_coeff(x_final)
    plt.plot(x_final, y_final, label=year, color=color)
plt.legend()
plt.title("Total stars")    
plt.ylabel("Stars")
plt.xlabel("Day")    
plt.show()
