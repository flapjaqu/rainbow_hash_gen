# Rainbow Table Generator for MD5 Hashes

This tool generates rainbow tables for MD5 hashes to assist in password cracking through reverse lookups.

## Features

- Generate rainbow tables from wordlists
- Save and load rainbow tables for future use
- Lookup hashes in existing rainbow tables
- Progress tracking with tqdm
- JSON-based storage format

## Installation

1. Clone this repository
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Generate a new rainbow table
```bash
python rainbow_table_generator.py -w /path/to/wordlist.txt -o rainbow_table.json
```

### Lookup a hash in an existing rainbow table
```bash
python rainbow_table_generator.py --load rainbow_table.json --lookup 5f4dcc3b5aa765d61d8327deb882cf99
```

### Example with sample wordlist
1. Create a sample wordlist:
   ```bash
   echo -e "password\n123456\nqwerty\nletmein" > wordlist.txt
   ```

2. Generate rainbow table:
   ```bash
   python rainbow_table_generator.py -w wordlist.txt -o my_rainbow_table.json
   ```

3. Lookup a hash:
   ```bash
   python rainbow_table_generator.py --load my_rainbow_table.json --lookup 5f4dcc3b5aa765d61d8327deb882cf99
   ```
   (Should output "password")

## Notes

- This tool is for educational and authorized security testing only.
- MD5 is considered cryptographically broken and should not be used for password hashing in production.
- Rainbow tables can become very large depending on the wordlist size.
- For better performance with large wordlists, consider using a database instead of JSON.
