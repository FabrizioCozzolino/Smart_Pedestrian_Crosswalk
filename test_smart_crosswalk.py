import unittest
from mock import GPIO
from smart_crosswalk import SmartCrosswalk
from smart_crosswalk_error import SmartCrosswalkError
from unittest.mock import patch, MagicMock, call
from mock import GPIO


class TestSmartCrosswalk(unittest.TestCase):

    def setUp(self):
        self.crosswalk = SmartCrosswalk()

    @patch_object(GPIO, "output")
    def test_led_om(self, mock_output):
        self.crosswalk.set_beacon(True)
        self.assertTrue(self.crosswalk.beacon_on)
        mock_output.called_once_with(self.crosswalk.LED_PIN, GPIO.HIGH)

if __name__ == "__main__":
    unittest.main()