import logging
import logging.config
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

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

Base = declarative_base()

class EventDetails(Base):
    __tablename__ = "event"
    id = Column(Integer, primary_key = True)
    title = Column(String)
    location = Column(String)
    date = Column(String)

    invitee = relationship("InviteeDetails", back_populates="event")

    def __init__(self, title, location, date):
        self.title = title
        self.location = location
        self.date = date

    def __str__(self):
        return f"Event: {self.title} at {self.location} on {self.date}"


class InviteeDetails(Base):
    __tablename__ = "relatives"
    id = Column(Integer, primary_key= True, autoincrement=True)
    name = Column(String, nullable = True)
    email = Column(String, nullable = False)
    mobile = Column(Integer, nullable = True )
    rsvp = Column(String, default= 'No response')

    event_id = Column(Integer, ForeignKey("event.id"))
    event = relationship("EventDetails", back_populates="invitee")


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
        self.name: str = name
        self.email: str = email
        self.mobile: int = mobile
        self.rsvp: str = rsvp.lower()
        logging.info(f'Created new Invitee: {self.name} with RSVP {self.rsvp}')
        custom_logger.info(f'Created new Invitee: {self.name} with RSVP {self.rsvp}')

    def __repr__(self):
        """
        Returns a string representation of the InviteeDetails object.

        Returns:
            str: A string representation of the invitee's details.
        """
        return f"InviteeDetails(name={self.name}, email={self.email}, mobile={self.mobile}, rsvp={self.rsvp})"

    def get_rsvp(self):
        """
        Retrieves the RSVP status for the invitee.

        Returns:
            str: The RSVP status (e.g., "Yes", "No", "No response").
        """
        logging.info(f'Getting RSVP detail for {self.name}: {self.rsvp}')
        return self.rsvp

    def set_rsvp(self, rsvp):
        """
        Sets the RSVP status for the invitee after validating the response.

        Args:
            _rsvp (str): The new RSVP response from the invitee ("Yes", "No", "No response").

        Raises:
            ValueError: If the provided RSVP response is invalid.
        """
        try:
            if rsvp not in ["yes", "no", "no response"]:
                logging.warning(f'Invalid response from {self.name}: {rsvp}')
                raise ValueError("Invalid RSVP response. Provide a valid response")

            old_rsvp = self.rsvp
            self.rsvp = rsvp
            logging.info(f'RSVP for {self.name} is updated from {old_rsvp} to {self.rsvp}')
        except ValueError as e:
            logging.error(f"Error updating RSVP for {self.name}: {str(e)}")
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
                logging.warning(f'No RSVP response from {self.name}')
                raise ValueError("No response received")
            elif self.rsvp == "no":
                logging.info(f'{self.name} will not attend')
                return f"This guest will not attend"
            elif self.rsvp == "yes":
                logging.info(f'{self.name} will attend the event')
                return f"This guest is attending the event"
        except ValueError as e:
            logging.error(f'Error in RSVP info for {self.name}: {str(e)}')
            raise e



if __name__ == '__main__':
    engine = create_engine(r"sqlite+pysqlite:///C:\Users\BENLIN\Desktop\Sqlite3\invitee_db.db", echo=True)
    Session = sessionmaker(bind=engine)
    session = Session()
    Base.metadata.create_all(engine)

    event = EventDetails(title='Birthday', location='hall', date='10/05/2025')
    invitee = InviteeDetails(name='Ben', email='ben@gamil.com', mobile= 8825789895, rsvp= 'yes')
    invitee.event = event
    session.add_all([event, invitee])
    session.commit()
