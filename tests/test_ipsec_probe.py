import subprocess
import unittest
from unittest.mock import patch

from src.quantumagility.ipsec_probe import ipsec_scan

SA = """list-sa event {
  lab-hybrid {
    version = 2
    state = ESTABLISHED
    local-host = 127.0.0.1
    local-port = 500
    local-id = lab-initiator
    remote-host = 127.0.0.1
    remote-port = 500
    remote-id = lab-responder
    initiator = yes
    dh-group = CURVE_25519
    ake1 = ML_KEM_768
    child-sas {
      child {
        dh-group = ECP_384
        ake1 = ML_KEM_1024
      }
    }
  }
}
list-sas reply {
}
"""


class FixtureProbeTests(unittest.TestCase):
    def scan(self, output=SA, returncode=0, stderr=""):
        completed = subprocess.CompletedProcess([], returncode, output, stderr)
        with patch(
            "src.quantumagility.ipsec_probe.subprocess.run", return_value=completed
        ) as run:
            result = ipsec_scan("127.0.0.1", authorized=True, lab_fixture=True)
        run.assert_called_once_with(
            ["swanctl", "--list-sas", "--ike", "lab-hybrid", "--pretty"],
            capture_output=True,
            text=True,
            timeout=8,
        )
        return result

    def test_negotiated_ike_fields(self):
        result = self.scan()
        self.assertEqual(result["status"], "verified")
        self.assertEqual(result["classical_ke"], "X25519")
        self.assertEqual(result["additional_ke"], ["ML-KEM-768"])
        self.assertEqual(result["hybrid_kex"], "observed")

    def test_unrelated_fields_do_not_prove_hybrid(self):
        output = SA.replace("    ake1 = ML_KEM_768\n", "").replace(
            "lab-initiator\n", "lab-initiator-ML_KEM_768\n", 1
        )
        self.assertEqual(self.scan(output)["status"], "handshake_failed")
        output = SA.replace("    ake1 = ML_KEM_768\n", "")
        self.assertEqual(self.scan(output, stderr="ML_KEM_768")["additional_ke"], [])
        result = self.scan(SA.replace("lab-hybrid {", "other {"))
        self.assertEqual(result["status"], "handshake_failed")

    def test_peer_and_state_must_match(self):
        for old, new in (
            ("remote-host = 127.0.0.1", "remote-host = 127.0.0.2"),
            ("remote-port = 500", "remote-port = 4500"),
            ("remote-id = lab-responder", "remote-id = other"),
            ("state = ESTABLISHED", "state = CONNECTING"),
            ("initiator = yes", "initiator = no"),
        ):
            with self.subTest(field=old):
                result = self.scan(SA.replace(old, new))
                self.assertEqual(result["status"], "handshake_failed")

    def test_multiple_sas_do_not_combine_evidence(self):
        classical = SA.replace("    ake1 = ML_KEM_768\n", "")
        pq = SA.replace("    dh-group = CURVE_25519\n", "")
        event = classical.split("list-sas reply")[0]
        self.assertEqual(self.scan(event + pq)["status"], "handshake_failed")
        self.assertEqual(self.scan(event + SA)["status"], "verified")

    def test_other_algorithm_names(self):
        output = SA.replace("CURVE_25519", "ECP_384").replace(
            "ML_KEM_768", "ML_KEM_1024"
        )
        result = self.scan(output)
        self.assertEqual(result["classical_ke"], "ECP-384")
        self.assertEqual(result["additional_ke"], ["ML-KEM-1024"])

    def test_command_error_and_malformed_output_are_unknown(self):
        self.assertEqual(self.scan(SA, returncode=1)["status"], "unknown")
        self.assertEqual(self.scan(SA[:-4])["status"], "unknown")

    def test_unsupported_target_and_authorization_do_not_run_command(self):
        with patch("src.quantumagility.ipsec_probe.subprocess.run") as run:
            result = ipsec_scan("127.0.0.2", authorized=True, lab_fixture=True)
            self.assertEqual(result["status"], "unknown")
            result = ipsec_scan("127.0.0.1", 4500, authorized=True, lab_fixture=True)
            self.assertEqual(result["status"], "unknown")
            result = ipsec_scan("127.0.0.1", lab_fixture=True)
            self.assertEqual(result["status"], "not_authorized")
            run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
