import logging
import logging.config
import yaml


# logging.basicConfig(filename=r'C:\Users\BENLIN\Desktop\Algo_project\Invitee.log',
#                     filemode='w',
#                     format='%(asctime)s - %(levelname)s - %(message)s',
#                     datefmt='%H-%M-%S',
#                     level=logging.DEBUG,
#                     encoding='utf-8')
#
# stream_live = logging.getLogger()
# console_handler = logging.StreamHandler()
# console_handler.setLevel(logging.DEBUG)
# formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s - %(funcName)s - %(lineno)d')
# console_handler.setFormatter(formatter)
# stream_live.addHandler(console_handler)

# with open('logg.yaml', 'rt') as config_file:
#     config = yaml.safe_load(config_file.read())

# logging.config.dictConfig(config)

logging_dict = {
    'version': 1,

    'handlers': {
        'file':{
            'class': 'logging.FileHandler',
            'filename' : 'invitee.log',
            'mode' : 'a',
            'formatter': 'detailed',
            'encoding' : 'UTF-8'
            }
        },

        'root':{
            'level': 'DEBUG',
            'handlers' : ['file']
        },

        'custom_logg':{
            'level': 'DEBUG',
            'handlers':['file']
        },

        'formatters': {
            'detailed': {
                'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            }
        }
    }

logging.config.dictConfig(logging_dict)

class InviteeDetails:

    rsvp_contact = 1234567890
    invite_digital = "Invite.pdf"

    def __init__(self, name, email, mobile, rsvp):
        self._name : str = name
        self._email = email
        self._mobile : int = mobile
        self.rsvp : str = rsvp.lower()
        logging.info(f'Created new Invitee: {self._name} with RSVP {self.rsvp}')


    def __repr__(self):
        return f"InviteeDetails(name={self._name}, email={self._email}, mobile={self._mobile}, rsvp={self.rsvp})"

    def get_rsvp(self):
        logging.info(f'Getting RSVP detail for {self._name}: {self.rsvp}')
        return self.rsvp

    # def set_rsvp(self, _rsvp):
    #     try:
    #         if _rsvp not in ["Yes", "No", "No response"]:
    #             logging.warning(f'Invalid response from {self._name}: {_rsvp}')
    #             raise ValueError("Invalid rsvp response. Provide valid response")
    #     old_rsvp = self.rsvp
    #     self.rsvp = _rsvp
    #     logging.info(f'RSVP for {self._name} is updated from {old_rsvp} to {self.rsvp}')
    #     except ValueError as e:
    #     # logging.error(f"Error updating RSVP for {self._name}: {str(e)}")
    #     raise e
    def set_rsvp(self, _rsvp):
        try:
            # Check if the RSVP response is valid
            if _rsvp not in ["yes", "no", "no response"]:
                logging.warning(f'Invalid response from {self._name}: {_rsvp}')
                raise ValueError("Invalid RSVP response. Provide a valid response")


            old_rsvp = self.rsvp
            self.rsvp = _rsvp
            logging.info(f'RSVP for {self._name} is updated from {old_rsvp} to {self.rsvp}')

        except ValueError as e:
            logging.error(f"Error updating RSVP for {self._name}: {str(e)}")
            raise e

    def rsvp_info(self):
        try:
            if self.rsvp == "No response":
                logging.warning(f'No RSVP response from {self._name}')
                raise ValueError("No response received")
            elif self.rsvp == "No":
                logging.info(f'{self._name} will not attend')
                return f"This guest will not attend"
            elif self.rsvp == "Yes":
                logging.info(f'{self._name} will attend the event')
                return f"This guest is attend the event"
        except ValueError as e:
            logging.error(f'Error in RSVP info for {self._name}: {str(e)}')
            raise e


if __name__ == '__main__':
    invitee = InviteeDetails("John Doe", "john.doe@example.com", "1234567890", "--")
    rsvp_status = invitee.get_rsvp()
    info_message = invitee.rsvp_info()