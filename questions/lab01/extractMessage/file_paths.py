import os

def get_file_path(directory):
  return lambda filename: os.path.join(directory, filename)
