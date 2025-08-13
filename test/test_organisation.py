# test_organization.py
import unittest
from src.organisation import Organisation

# Create an organization
class TestOrganisation(unittest.TestCase):
    # test that we create a name
    def test_add_organisation(self):
        org = Organisation('Jacob Org')
        self.assertEqual(org.name, 'Jacob Org')
    def test_can_add_contact(self):
        org = Organisation('Jacob Org')
        contact = Organisation('')



    #pass
        # arrange
       

        # act
   
        #assert


    # Step 3

        # Create an organisation

        # Create a contact
 
        # Add contact to organisation
 
        # Check if contact is added to the organisation