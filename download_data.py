import requests

download_urls = ["https://mapfiles.nrel.gov/data/solar/2fd6592416e53e378096ba65c4931e3a.zip", "https://mapfiles.nrel.gov/data/solar/104aa3995223be3aac74f22b787f709a.zip", "https://mapfiles.nrel.gov/data/solar/1040ec9a3475e24b45946864071216cf.zip", "https://mapfiles.nrel.gov/data/solar/bc168553caf2250e728b05dc0d693d0d.zip", "https://mapfiles.nrel.gov/data/solar/8c6d2571e2b56b52d8658a4d8e1013a3.zip", "https://mapfiles.nrel.gov/data/solar/2bea2eab0d75ae10c05ff2e2d2b7690d.zip", "https://mapfiles.nrel.gov/data/solar/2e50a3a10c445d6468918113455253f9.zip", "https://mapfiles.nrel.gov/data/solar/c313950c742be0a0594b5fb370836e5b.zip", "https://mapfiles.nrel.gov/data/solar/7ce9305dffdd96499d717df8f34e3665.zip", "https://mapfiles.nrel.gov/data/solar/bc0e2ada1e638f1404892188e5401964.zip", "https://mapfiles.nrel.gov/data/solar/2e4b5aae0b4730d0028dc5d3f96b394f.zip", "https://mapfiles.nrel.gov/data/solar/820b6e2a455d6c7dae232c45c28e1e90.zip", "https://mapfiles.nrel.gov/data/solar/e15a10f9e8bfff4c954cabfb7f672c52.zip", "https://mapfiles.nrel.gov/data/solar/b333db9ecedf4b05d7b10d6898986d6a.zip", "https://mapfiles.nrel.gov/data/solar/b481af30eaea503dba778e9a779381af.zip", "https://mapfiles.nrel.gov/data/solar/7c0beae4db3945b17b058637f3faa4c9.zip", "https://mapfiles.nrel.gov/data/solar/9dc2d888b84c2e1eb069b751871137e7.zip", "https://mapfiles.nrel.gov/data/solar/c005f7524235cd7bfff72311dcee1347.zip"]
years = ["2005", "2006", "2007", "2008", "2009", "2010", "2011", "2012", "2013", "2014", "2015", "2016", "2017", "2018", "2019", "2020", "2021", "2022"]


def download_url(url, save_path, chunk_size=128):
    r = requests.get(url, stream=True)
    with open(save_path, 'wb') as fd:
        for chunk in r.iter_content(chunk_size=chunk_size):
            fd.write(chunk)

def main():
    for i in range(len(years)):
        download_url(download_urls[i], "./data/Izmir/{}.zip".format(years[i]))
        print("Downloaded {} data".format(years[i]))


if __name__ == "__main__":
    main()