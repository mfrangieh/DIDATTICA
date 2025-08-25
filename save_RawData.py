import os
import argparse
import inspect
import numpy as np
from obspy.clients.fdsn.mass_downloader import GlobalDomain,MassDownloader,Restrictions
from obspy import UTCDateTime
import time

from settings import Config

class chronoperf(object):
    """
    A context manager for measuring the performance of a code block.
    """
    def __init__(self,end_msg,start_msg=None):
        self.start_msg = start_msg
        self.end_msg = end_msg
    def __enter__(self):
        if self.start_msg:
            print(self.start_msg)
        self.start = time.time()
    def __exit__(self, type, value, traceback):
        self.end = time.time()
        print(f"{self.end_msg} {self.end - self.start:.0f}s")

def download_data(domain,
                provider,
                network,
                RestrictionsParams,
                download_chunk_size_in_mb,
                threads_per_client,
                mseed_storage,
                stationxml_storage):
    """
    mass download data of networks stations from specified providers, with restrictions
    """
    with chronoperf(end_msg=f'{inspect.stack()[0][3]}'):
        RestrictionsParams['network']=network

        mdl = MassDownloader(providers=[provider])
        mdl.download(domain=domain,
                    restrictions=Restrictions(**RestrictionsParams), 
                    download_chunk_size_in_mb=download_chunk_size_in_mb,
                    threads_per_client=threads_per_client, 
                    mseed_storage=mseed_storage,
                    stationxml_storage=stationxml_storage,
                    print_report=False)

# Description
parser = argparse.ArgumentParser(
                    prog=os.path.basename(__file__),
                    description="Download data from global networks")
print(parser.description)

# PARAMETERS
cfg=Config()
params=cfg.p

# download parameters
print(f'Download parameters\n{params.download}\n')

# band priorities is a local variable to define channel priorities 
band_priorities=params.restrictions.band_priorities
# remove band_priorities key and list (it will be replace with channel priorities later)
delattr(params.restrictions,'band_priorities')

# set params.restrictions starttime and endtime with DownloadParams date to download 1 day of data with buffer time
for day in np.arange(UTCDateTime(params.period.start),UTCDateTime(params.period.end),86400):
    params.restrictions.starttime=UTCDateTime(day) - params.download.buffertime*3600
    params.restrictions.endtime=UTCDateTime(day)+86400 + params.download.buffertime*3600
    print(f'Restrictions\n{params.restrictions}\n')

    # tempory folder to save data
    DwldFolder=f'{cfg.RawDataRoot()}{day.strftime("%Y-%m-%d")}/'
    os.makedirs(DwldFolder,exist_ok=True)
    print(f'Data will be saved in {DwldFolder}\n')

    # make folders to store stations data
    stationxml_storage=f'{DwldFolder}xml.nosync/'
    os.makedirs(stationxml_storage,exist_ok=True)

    # get data component by component
    for component in params.components:

        # channel_priority key and list is updated for each component
        params.restrictions.channel_priorities=[f'{band}{component}' for band in band_priorities]
        [print(f'{key} {val}') for key,val in vars(params.restrictions).items()]

        # make folders to store waveforms
        mseed_storage=f'{DwldFolder}waveforms.nosync/'
        os.makedirs(mseed_storage,exist_ok=True)

        with chronoperf(start_msg=f"Downloading {component} data",
                        end_msg=f"saved data {component} from {params.restrictions.starttime} to {params.restrictions.endtime}"
                                +f"in {DwldFolder}waveforms.nosync/"):
            
            # data providers (e.g IRIS, RESIF, GFZ ...)
            for provider in vars(params.NetworksProviders).keys():

                # seismological networks (e.g Geoscope [G], Geofon [GE], Global Seismologoal Network [GSN] ...)
                for network in vars(params.NetworksProviders)[provider]:
                    print((f'\n{provider} {network}'))
                    
                    download_data(domain=GlobalDomain(),
                                provider=provider,
                                network=network,
                                RestrictionsParams=vars(params.restrictions),
                                download_chunk_size_in_mb=params.download.download_chunk_size_in_mb,
                                threads_per_client=params.download.threads_per_client,
                                mseed_storage=mseed_storage,
                                stationxml_storage=stationxml_storage)
                    
                    download_data(domain=GlobalDomain(),
                                provider=provider,
                                network=network,
                                RestrictionsParams=vars(params.restrictions),
                                download_chunk_size_in_mb=params.download.download_chunk_size_in_mb,
                                threads_per_client=params.download.threads_per_client,
                                mseed_storage=mseed_storage,
                                stationxml_storage=stationxml_storage)
                    
                    download_data(domain=GlobalDomain(),
                                provider=provider,
                                network=network,
                                RestrictionsParams=vars(params.restrictions),
                                download_chunk_size_in_mb=params.download.download_chunk_size_in_mb,
                                threads_per_client=params.download.threads_per_client,
                                mseed_storage=mseed_storage,
                                stationxml_storage=stationxml_storage)