import os, re
import xml.etree.ElementTree as ElementTree
from datetime import timedelta
from . import proxy, time

DEPTH_IMMEDIATES = 'immediates'
DEPTH_EMPTY = 'empty'
DEPTH_INFINITY = 'infinity'

def checkout(repository_url, destination_directory, revision_time=None,
             password=None):
    command = [
        'svn',
        'checkout',
        repository_url,
        destination_directory,
        '--depth', DEPTH_INFINITY,
    ]
    if password:
        command += ['--password', password]

    if revision_time:
        revision = get_revision(revision_time)
        command += [
            '-r',
            revision,
        ]

    proxy.execute(command)

def update(target, depth=DEPTH_INFINITY, revision_time=None,
           password=None):
    command = [
        'svn',
        'update',
        '--set-depth',
        depth,
        target,
    ]
    if password:
        command += ['--password', password]

    if revision_time:
        revision = get_revision(revision_time)
        command += [
            '-r',
            revision,
        ]

    proxy.execute(command)

def add(target, password=None):
    command = [
        'svn',
        'add',
        target,
    ]
    if password:
        command += ['--password', password]

    proxy.execute(command)

def revert(target, password=None):
    command = [
        'svn',
        'revert',
        target,
    ]
    if password:
        command += ['--password', password]

    proxy.execute(command)

def get_log(target, start_time=None, end_time=None, password=None):
    if start_time and end_time:
        revision = '{}:{}'.format(get_revision(end_time), get_revision(start_time))
        command = [
            'svn',
            'log',
            '-q',
            '--xml',
            '-r', revision,
            target
        ]
    else:
        command = [
            'svn',
            'log',
            '-q',
            '--xml',
            target
        ]

    if password:
        command += ['--password', password]

    process = proxy.execute(command, stdout=proxy.PIPE)
    if process['returncode'] != 0:
        return None

    element = ElementTree.fromstring(process['stdout'])
    return element

def get_late_add_deadline(assignment_url, days, password=None):
    from svn import remote

    initial_time = list(remote.RemoteClient(assignment_url,
                                            password=password).log_default())[-1].date
    return initial_time.replace(hour=20) + timedelta(days=days, hours=7)

def get_revision(revision_time):
    return '{{{}}}'.format(time.to_timestamp(revision_time))
