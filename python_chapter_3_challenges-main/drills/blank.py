# class Cohort():
    
#     def __init__(self):
#         self.students = []
    
#     def add_student(self, dict):
#         self.students.append(dict)

#     def list_students(self):
#         return list(self.students)

#     def list_employed_by(self, search):
#         employed = []
#         for i in self.students:
#             if i['employer'] == search:
#                 employed.append(i)
        
#         return employed
    


# subject = Cohort()

# subject.add_student(
#             {'name': 'Gene', 'employer': 'Atlantis Digital'})
# subject.add_student(
#             {'name': 'Petra', 'employer': 'Atlantis Digital'})
# subject.add_student({'name': 'Jaspal', 'employer': 'Mercia Digital'})

# print(subject.list_students())
# print(subject.list_employed_by('Atlantis Digital'))


class Person():
    
    def __init__(self, dict):
        self.complex_dict = dict
        
    def get_work_address(self):
        self.building_street_list = self.complex_dict['addresses']
        self.building = ''
        self.street = ''

        for key in self.building_street_list:
            if key['name'] == 'work':
                self.building = key['building']
                self.street = key['street']
        return f'{self.building} {self.street}'
    
    def get_home_address(self):
        self.building_street_list = self.complex_dict['addresses']

        for key in self.building_street_list:
            if key['name'] == 'home':
                self.building = key['building']
                self.street = key['street']
        return f'{self.building} {self.street}'

    def get_pets(self):
        self.name = self.complex_dict['name']

        self.pets_lists = self.complex_dict['pets']
        self.name_list = []
        self.animal_list = []
        count = 0

        for key in self.pets_lists:
            self.name_list.append(key['name'])
            count = count + 1
            print(self.name_list)
        # for key in self.complex_dict:
            self.animal_list.append(key['animal'])
            print(self.animal_list)

        return f'{self.name} has {count} pets: a {self.animal_list[0]} called {self.name_list[0]}, a {self.animal_list[1]} called {self.name_list[1]}, a {self.animal_list[2]} called {self.name_list[2]}'

subject = Person({
        'name': 'Jo',
        'pets': [
            {'name': 'Paulo', 'animal': 'cat'},
            {'name': 'Edith', 'animal': 'dog'},
            {'name': 'Pawel', 'animal': 'goldfish'}
        ],
        'addresses': [
            {'name': 'work', 'building': '12', 'street': 'Whitehall'},
            {'name': 'home', 'building': '1', 'street': 'North Lane'}
        ]
        })

    
    

print(subject.get_work_address())
print(subject.get_home_address())
print(subject.get_pets())
    # assert subject.get_work_address() == '12 Whitehall'