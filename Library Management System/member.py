from datetime import datetime


class Member:

    next_member_id = 101

    def __init__(self, name, phone_no, email):
        self.name = name
        self.phone_no = phone_no
        self.email = email
        self.__member_id = Member.next_member_id
        Member.next_member_id += 1
        self.added_at = datetime.now().strftime("%d-%m-%Y %H-%M-%S")

    def get_member_id(self):
        return self.__member_id

    def show_details(self):
        print("------ Member Details ------")
        print("Name:", self.name)
        print("Phone No:", self.phone_no)
        print("Email:", self.email)
        print("Member Id:", self.get_member_id())
        print("Added At:", self.added_at)
        print("-----------------------------")

    def load_data(self, member_id, added_at):
        self._Member__member_id = member_id
        self.added_at = added_at
