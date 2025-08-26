#  invite content, contact details, [name, email, mobile number mandatory], RSVP optional,

class InviteeDetails():

    rsvp_contact = 1234567890
    invite_digital = "Invite.pdf"

    def __init__(self, name, email, mobile, rsvp):
        self._name = name
        self._email = email
        self._mobile = mobile
        self.rsvp = rsvp

    def send_invite(self):
        """
        send invite content in all languages to mobile
        :return:
        """
        print(f"Invite sent successfully to mobile {self._mobile} for {self._name}")

    def rsvp_details(self):
        """
        rsvp stated : I am attending, I am not attending, No response
        :return:
        """
        match self.rsvp:
            case "Attending":
                print(f"RSVP for {self._name} is attending")
            case "Not Attending":
                print(f"RSVP for {self._name} is not attending")
            case "No response":
                print(f"RSVP for {self._name} to be rem")
            case _:
                pass

    def __str__(self):
        return f'{self._name} with {self._mobile} has rsvp status: {self.rsvp}'


class RelativeContact(InviteeDetails):
    def send_invite(self):
        super().send_invite()
        # print(f"Invite sent successfully to mobile {self.mobile} for {self.name}")


class CloseFriends(RelativeContact):

    pass


#  Opps concepts, MRO, passing parameters into methods
#  Assignment -> Create a separate class for RelativeContact and
#  InviteDetails class inherits from
#  Clue use super().__init__

# test1 = InviteeDetails(name='a1', email='a1@email.com', mobile=987654311, rsvp='No response')
# test1.rsvp
# 'No response'
# test1
# <__main__.InviteeDetails object at 0x00000200C47AFAA0>
# test1()
# Traceback (most recent call last):
#   File "C:\Program Files\JetBrains\PyCharm 2022.1.3\plugins\python-ce\helpers\pydev\pydevconsole.py", line 364, in runcode
#     coro = func()
#            ^^^^^^
#   File "<input>", line 1, in <module>
# TypeError: 'InviteeDetails' object is not callable


#