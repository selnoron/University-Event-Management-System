# PA2 v0.2.0 — before execution
R1 / T10. Can competing requests oversell the last seat?
Use a file-backed SQLite test database on Windows, Django 5.2, four independent worker connections synchronized by a barrier. For each of ten fresh events seed one of two seats and race four distinct synthetic students. Require exactly one accepted and three full results, two distinct persisted participants including the initial one and zero exceptions in every round. Repeat on PostgreSQL before deployment. A failure blocks release. Run python manage.py test -v 2 without parallel test processes.

