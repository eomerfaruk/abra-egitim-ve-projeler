

class Employee:

    def raisee(self):
        raise_rate = 0.1
        return 100 + 100 *raise_rate


class CompEng(Employee): # employee clasından miras alındı 

    def raisee(self): #bu method farklı sekilde kullanılarak bu classta   polimorfizm yapmıs olyoruz
        raise_rate = 0.2
        return 100 + 100* raise_rate



class EEE(Employee):
    def raisee(self):
        raise_rate = 0.3
        return 100 + 100 * raise_rate


e1 = Employee()
ce = CompEng()
eee = EEE()

# metot isimleri aynı ama içerik farklı sonuclarda farklı olmus oluyor
e1.raisee()
ce.raisee()
eee.raisee()
    