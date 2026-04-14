class dad():
    def d1(self):
        print('dad d-fun1')

    def d2(self):
        print('dad d-fun2')


class mom(dad):
    def m1(self):
        print('mom m-fun1')

    def m2(self):
        print('mom m-fun2')


class sis(mom ,dad):
    def s1(self):
        print('sis s-fun1')

    def s2(self):
        print('sis s-fun2')


class me(sis):
    def f1(self):
        print('emty')


deva =sis()

deva.d1()
deva.s2()

    

