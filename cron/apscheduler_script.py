# -*- coding: utf-8 -*-
"""
Created on Wed Jan 17 19:37:51 2024

@author: Jeyak
"""

# import logging

# logging.basicConfig()
# logging.getLogger('apscheduler').setLevel(logging.DEBUG)



application_id = 'DM101447'

from config.constants import LegalCommTemplate
from utils.communication import LegalCommunicationUtil
from service.legal_events import LegalEvents
from scheduler import comm_scheduler

comm_scheduler.start_scheduler()

LegalCommunicationUtil(application_id, property_id=None) \
.add_parser(LegalEvents.escalate_to_lm_parser) \
.add_handler(LegalEvents.escalate_to_lm_event_handler) \
.schedule_job(
    LegalCommTemplate.TAT_ASSIGN_CASE_ESCALATE_TO_LM,
    data={} # Optional
)

#! comm_scheduler.shutdown_scheduler()


# import logging

# logging.basicConfig(filename='scheduler.log', filemode='w', format='%(name)s - %(levelname)s - %(message)s')
# logger = logging.getLogger(__name__)
# logger.exception("this error")

# ----------------------------------------------------------------------------


# import pickle
from pymongo import MongoClient
from requests.models import Request
from apscheduler.jobstores.mongodb import MongoDBJobStore

# MONGODB_URL = 'mongodb://192.168.117.138:27017/?retryWrites=true&serverSelectionTimeoutMS=5000&connectTimeoutMS=10000'
MONGODB_URL = 'mongodb://localhost:27017/'
DB_NAME = 'cgcl_los'
collection_name = 'scheduler_jobs'
request = Request()
        
class Job:
    def __init__(self):
        # connection to docDB
        print(f'Connecting to <{MONGODB_URL}>....')
        self.mongoClient = MongoClient(MONGODB_URL)
        
        # getting database from the cluster
        database = self.mongoClient[DB_NAME]
        self.collection = database[collection_name]
        
    def find_one_by_params_with_projection(self, params: dict, project_dict: dict, with_id: int = 0):
        params['is_deleted'] = False
        project_dict['_id'] = with_id
        project_dict['abc'] = 1
        return self.collection.find_one(params, project_dict)

    def find_one_by_params(self, request, **params):
        print('Find by params...', request)
        # params['is_deleted'] = False
        sort_by = params.get('sort', [])
        if params.get('sort'):
            params.pop('sort')
        return self.collection.find_one(params, sort=sort_by)
    
    def get_job(self):
        cond = {'_id': 'cghfl_legal_email_tat_assign_case_escalate_to_lm_1705518944428'}
        j = MongoDBJobStore(database=DB_NAME, collection=collection_name, client=self.mongoClient)
        # job = j._get_jobs(cond)
        
        d = self.find_one_by_params(request, **cond); print(d);
        job = j._reconstitute_job(d['job_state'])
        print(job)


# j = Job(); j.get_job();


