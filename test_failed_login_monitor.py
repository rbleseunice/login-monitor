from failed_login_monitor import count_failures

def test_count_failures(tmp_path):
    sample_log = tmp_path / "auth.log"
    sample_log.write_text(
        "Dec 15 02:00:01 host sshd[100]: pam_unix(sshd:auth): authentication failure; user=admin\n"
        "Dec 15 02:00:05 host sshd[101]: Accepted password for eunice\n"
        "Dec 15 02:00:10 host sudo: pam_unix(sudo:auth): authentication failure; user=eunice\n"
     )
    assert count_failures(str(sample_log)) == 2

def test_no_failures(tmp_path):
    sample_log = tmp_path / "auth.log"
    sample_log.write_text(
        "Dec 15 02:00:05 host sshd[101]: Accepted password for eunice\n"
        "Dec 15 02:00:06 host sudo: session opened for user root\n"
    )
    assert count_failures(str(sample_log)) == 0
