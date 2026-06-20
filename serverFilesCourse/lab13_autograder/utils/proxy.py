import os, subprocess, threading

DEVNULL = open(os.devnull, 'wb')
PIPE = subprocess.PIPE

class TimedProxy(threading.Thread):
  def __init__(self, command, **kwargs):
    threading.Thread.__init__(self)
    self.command = command
    self.timeout = kwargs.get('timeout', None)
    self.stdout = kwargs.get('stdout', DEVNULL)
    # self.stderr = kwargs.get('stderr', DEVNULL)
    self.stderr = kwargs.get('stderr', None)
    self.shell = kwargs.get('shell', False)
    self.timed_out = False

  def run(self):
    self.process = subprocess.Popen(
      self.command,
      stdout=self.stdout,
      stderr=self.stderr,
      shell=self.shell,
    )

    self.out, self.err = self.process.communicate()
    self.returncode = self.process.returncode

  def execute(self):
    self.start()
    self.join(self.timeout)

    if self.is_alive():
      self.process.kill()
      self.returncode = -1
      self.timed_out = True
      self.join()

def execute(command, **kwargs):
  timedProxy = TimedProxy(command, **kwargs)
  timedProxy.execute()

  timedProxy.out = timedProxy.out is not None and timedProxy.out.decode('utf-8', 'replace')
  timedProxy.err = timedProxy.err is not None and timedProxy.err.decode('utf-8', 'replace')

  return {
    'returncode': timedProxy.returncode,
    'stdout': timedProxy.out,
    'stderr': timedProxy.err,
    'timed_out': timedProxy.timed_out,
  }
