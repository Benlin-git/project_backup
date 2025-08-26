import logging
import logging.config
import yaml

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

    'loggers': {
        'root':{
            'level': 'DEBUG',
            'handlers' : ['file']
        },

        'custom_logg':{
            'level': 'INFO',
            'handlers':['file'],
            'propagate': True
        }
    },

    'formatters': {
        'detailed': {
            'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        }
    }
}

logging.config.dictConfig(logging_dict)

custom_logger = logging.getLogger('custom_logg')
custom_logger.info("This is an info message from my_module")

class InviteeDetails:

    rsvp_contact = 1234567890
    invite_digital = "Invite.pdf"

    def __init__(self, name, email, mobile, rsvp):
        """
        Initializes a new InviteeDetails object with the provided details.

        Args:
            name (str): The name of the invitee.
            email (str): The email address of the invitee.
            mobile (int): The mobile number of the invitee.
            rsvp (str): The RSVP response from the invitee ("Yes", "No", or "No response").
        """
        self._name: str = name
        self._email: str = email
        self._mobile: int = mobile
        self.rsvp: str = rsvp.lower()
        logging.info(f'Created new Invitee: {self._name} with RSVP {self.rsvp}')

    def __repr__(self):
        """
        Returns a string representation of the InviteeDetails object.

        Returns:
            str: A string representation of the invitee's details.
        """
        return f"InviteeDetails(name={self._name}, email={self._email}, mobile={self._mobile}, rsvp={self.rsvp})"

    def get_rsvp(self):
        """
        Retrieves the RSVP status for the invitee.

        Returns:
            str: The RSVP status (e.g., "Yes", "No", "No response").
        """
        logging.info(f'Getting RSVP detail for {self._name}: {self.rsvp}')
        return self.rsvp

    def set_rsvp(self, _rsvp):
        """
        Sets the RSVP status for the invitee after validating the response.

        Args:
            _rsvp (str): The new RSVP response from the invitee ("Yes", "No", "No response").

        Raises:
            ValueError: If the provided RSVP response is invalid.
        """
        try:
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
        """
        Provides RSVP-related information about the invitee based on the RSVP status.

        Returns:
            str: A message indicating whether the invitee will attend the event, will not attend, or hasn't responded.

        Raises:
            ValueError: If no RSVP response has been received or if an error occurs.
        """
        try:
            if self.rsvp == "no response":
                logging.warning(f'No RSVP response from {self._name}')
                raise ValueError("No response received")
            elif self.rsvp == "no":
                logging.info(f'{self._name} will not attend')
                return f"This guest will not attend"
            elif self.rsvp == "yes":
                logging.info(f'{self._name} will attend the event')
                return f"This guest is attending the event"
        except ValueError as e:
            logging.error(f'Error in RSVP info for {self._name}: {str(e)}')
            raise e

if __name__ == '__main__':
    invitee = InviteeDetails("John Doe", "john.doe@example.com", 1234567890, "--")
    rsvp_status = invitee.get_rsvp()
    info_message = invitee.rsvp_info()
