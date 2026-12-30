class mother():
    def __init__(self,name):
        self.name = name

    def mother_name(self):
        print("Mother's name is:")
        print(self.name)
class father():
    def __init__(self,name):
        self.name = name 

    def father_name(self):
        print("Father's name is:")
        print(self.name)    

class child(mother,father):
    def __init__(self,mother_name,father_name):
        mother.__init__(self,mother_name)
        father.__init__(self,father_name)