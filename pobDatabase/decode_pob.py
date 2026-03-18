import base64
import zlib
import os
import sys
import requests
import argparse

def decode_pob_code(pob_code):
    try:
        # Standard PoB base64 uses '-' and '_' instead of '+' and '/'
        pob_code = pob_code.strip().replace('-', '+').replace('_', '/')
        compressed_data = base64.b64decode(pob_code)
        xml_data = zlib.decompress(compressed_data)
        return xml_data.decode('utf-8')
    except Exception as e:
        raise ValueError(f"Failed to decode PoB code: {str(e)}")

def fetch_pobb_raw(url):
    if "/raw" not in url:
        if "pobb.in" in url:
            url = url.rstrip('/') + "/raw"
        else:
            # For other sites, we'd need more logic, but pobb.in is most common
            pass
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.text.strip()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Decode PoB export codes or URLs into XML.")
    parser.add_argument("source", help="Base64 string, URL (pobb.in), or path to a file containing the code.")
    parser.add_argument("--output", help="Output XML filename", default="build_decoded.xml")
    
    args = parser.parse_args()
    
    code = ""
    # 1. Check if URL
    if args.source.startswith("http"):
        print(f"Fetching from URL: {args.source}...")
        try:
            code = fetch_pobb_raw(args.source)
        except Exception as e:
            print(f"Error fetching URL: {e}")
            sys.exit(1)
    # 2. Check if File
    elif os.path.exists(args.source):
        print(f"Reading from file: {args.source}...")
        with open(args.source, 'r', encoding='utf-8') as f:
            code = f.read().strip()
    # 3. Assume raw string
    else:
        code = args.source

    try:
        xml_result = decode_pob_code(code)
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(xml_result)
        print(f"Successfully decoded. XML saved to: {args.output}")
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
