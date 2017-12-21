import ConfigParser
import sys
import os
class BaseConfig(object):
    """
        Generic Config Object.
    """
    def __init__(self):
        config = ConfigParser.RawConfigParser()
        path=os.path.dirname( os.path.realpath(__file__))
        config_path = path + '/../config.ini'
        config.read(config_path)
        self.redis = config.get('configuration','redis')
        self.redisbackend = 'redis://%s/0' % self.redis
        self.redisbroker = 'redis://%s/1' % self.redis
        self.windows_vm = config.get('vms','windows')
        self.osx_vm = config.get('vms','osx')
        self.nix_vm = config.get('vms','linux')
        self.slack_enabled = config.get('reporting', 'slack_enabled')
        self.slack_endpoint = config.get('reporting', 'slack')
        self.db_enabled = config.get('db', 'enabled')
        os.environ['VAGRANT_CWD'] = config.get('configuration', 'vagrantlocation')
        os.environ['aws_region'] = config.get('aws ','aws_region')
        os.environ['aws_keypair'] = config.get ('aws','aws_keypair')
        os.environ['aws_ami'] = config.get('aws','aws_ami')
        os.environ['instance_type'] = config.get('aws','instance_type')
        os.environ['aws_security_group'] = config.get('aws','aws_security_group')
        os.environ['aws_subnet_id'] = config.get('aws','aws_subnet_id')
        os.environ['vagrant_winrm_password'] = config.get('vagrant','winrm_password')
        os.enviorn['spot_instance'] = config.get('aws','spot_instance')
        os.enviorn['aws_spot_max_price'] = config.get('aws', 'spot_max_price')