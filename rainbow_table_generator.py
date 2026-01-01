import hashlib
import os
import json
from tqdm import tqdm

class RainbowTableGenerator:
    def __init__(self, wordlist_path, output_file='rainbow_table.json'):
        """
        Initialize the rainbow table generator.
        
        Args:
            wordlist_path (str): Path to the wordlist file
            output_file (str): Path to save the rainbow table
        """
        self.wordlist_path = wordlist_path
        self.output_file = output_file
        self.rainbow_table = {}

    def generate_md5(self, text):
        """Generate MD5 hash of the input text."""
        return hashlib.md5(text.strip().encode('utf-8')).hexdigest()

    def build_rainbow_table(self):
        """Build the rainbow table from the wordlist."""
        try:
            # Get total number of lines for progress bar
            total_lines = sum(1 for _ in open(self.wordlist_path, 'r', encoding='utf-8', errors='ignore'))
            
            print(f"[+] Building rainbow table from {self.wordlist_path}")
            print(f"[+] This may take a while depending on the wordlist size...")
            
            with open(self.wordlist_path, 'r', encoding='utf-8', errors='ignore') as f:
                for word in tqdm(f, total=total_lines, unit='words'):
                    word = word.strip()
                    if word:  # Skip empty lines
                        hash_md5 = self.generate_md5(word)
                        self.rainbow_table[hash_md5] = word
            
            print(f"[+] Rainbow table built with {len(self.rainbow_table)} entries")
            return True
            
        except Exception as e:
            print(f"[-] Error building rainbow table: {str(e)}")
            return False

    def save_rainbow_table(self):
        """Save the rainbow table to a file."""
        try:
            with open(self.output_file, 'w') as f:
                json.dump(self.rainbow_table, f)
            print(f"[+] Rainbow table saved to {self.output_file}")
            return True
        except Exception as e:
            print(f"[-] Error saving rainbow table: {str(e)}")
            return False

    def load_rainbow_table(self, file_path=None):
        """Load a rainbow table from file."""
        try:
            path = file_path or self.output_file
            with open(path, 'r') as f:
                self.rainbow_table = json.load(f)
            print(f"[+] Loaded rainbow table with {len(self.rainbow_table)} entries")
            return True
        except Exception as e:
            print(f"[-] Error loading rainbow table: {str(e)}")
            return False

    def lookup_hash(self, hash_value):
        """Look up a hash in the rainbow table."""
        return self.rainbow_table.get(hash_value, "Hash not found in rainbow table")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description='Rainbow Table Generator for MD5 Hashes')
    parser.add_argument('-w', '--wordlist', help='Path to wordlist file', required=True)
    parser.add_argument('-o', '--output', help='Output file for rainbow table', default='rainbow_table.json')
    parser.add_argument('-l', '--lookup', help='Lookup a specific hash in the table')
    parser.add_argument('--load', help='Load an existing rainbow table file')
    
    args = parser.parse_args()
    
    if args.load:
        # Load existing rainbow table
        rt = RainbowTableGenerator('')
        if rt.load_rainbow_table(args.load):
            if args.lookup:
                result = rt.lookup_hash(args.lookup)
                print(f"[+] Lookup result for {args.lookup}: {result}")
    else:
        # Generate new rainbow table
        if not os.path.isfile(args.wordlist):
            print(f"[-] Error: Wordlist file '{args.wordlist}' not found")
            return
            
        rt = RainbowTableGenerator(args.wordlist, args.output)
        if rt.build_rainbow_table():
            rt.save_rainbow_table()
            
            if args.lookup:
                result = rt.lookup_hash(args.lookup)
                print(f"[+] Lookup result for {args.lookup}: {result}")


if __name__ == "__main__":
    main()
