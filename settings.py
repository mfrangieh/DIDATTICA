import json
import argparse
from obspy import UTCDateTime

class Config():
    def __init__(self):
        self.p=json.loads(open(f"params.json",'r').read(),
                            object_hook=lambda d: argparse.Namespace(**d))

    def RawDataRoot(self):
        """
        return path to raw data
        """
        return self.p.DataRoots.RawDataRoot

    def CleanDataRoot(self):
        """
        return path of folder with preprocessed data
        """
        return self.p.DataRoots.CleanDataRoot 

    def VelocityModelsFolder(self):
        """
        return path to velocity model folder
        """
        return self.p.DataRoots.VelocityModelsFolder

    def FiguresFolder(self):
        """
        return path of folder to save figures
        """
        return self.p.DataRoots.ProdFolder+'FIGURES/'