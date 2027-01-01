# Contributing

Use synthetic fixtures only. Describe the failure case, add a failing focused test, implement the smallest correction, and run `python3 -B -m unittest discover -s tests -v`. Document changes to the JSON contract and conservative default behavior. Do not add external side effects, real records, credentials or provider exports. Never open a public issue containing sensitive information.
