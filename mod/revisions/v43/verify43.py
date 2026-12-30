from army_limit43 import OUT, LIB, verify, ZipFile
from test_necromancer_chain import sim
if __name__ == '__main__':
    verify(OUT)
    with ZipFile(OUT) as z:
        data=z.read(LIB)
    for route in ('near','collision'):
        for typ in (0,19):
            for opts in ({},{'full':True},{'seen':True},{'skill':False}):
                sim(data,typ,route,**opts)
    print('PASS signed image: both paths, both source types, duplicate, cap and disabled skill')
