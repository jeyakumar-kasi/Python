# -*- coding: utf-8 -*-
"""
Created on Wed Jul 26 22:54:00 2023

@author: JeyakumarKasi
"""

from pymongo import MongoClient
from requests.models import Request

request = Request()

# MONGODB_URL = 'mongodb://192.168.117.138:27017/?retryWrites=true&serverSelectionTimeoutMS=5000&connectTimeoutMS=10000'
MONGODB_URL = 'mongodb://localhost:27017/'

# connection to docDB
print(f'Connecting to <{MONGODB_URL}>....')
mongoClient = MongoClient(MONGODB_URL)

DB_NAME = 'cgcl_los'
# getting database from the cluster
database = mongoClient[DB_NAME]

collection = database['scheduler_jobs']

def find_one_by_params_with_projection(params: dict, project_dict: dict, with_id: int = 0):
    params['is_deleted'] = False
    project_dict['_id'] = with_id
    project_dict['abc'] = 1
    return collection.find_one(params, project_dict)

def find_one_by_params(request, **params):
    print('Find by params...', request)
    params['is_deleted'] = False
    sort_by = params.get('sort', [])
    if params.get('sort'):
        params.pop('sort')
    return collection.find_one(params, sort=sort_by)





d = find_one_by_params({'_id': 'cghfl_legal_email_tat_assign_case_escalate_to_lm_1705503957877'})
print(d)




def f1():
    application_id = "9999"
    # lead_details= find_one_by_params(request, **{'application_id': str(application_id)})
    lead_data = find_one_by_params_with_projection(
        {'application_id': application_id},
        {'application_id': 1, 'lead_status': 1, 'applicant': 1},
        with_id=1
    )
    
    
    print(lead_data)
    if not lead_data.get('applicant', {}).get('primary', {}).get('bre_result') \
    or not any([applicant.get('bre_result') for applicant in lead_data.get('applicant', {}).get('co_applicant', [])]):
        print('Hitting BRE API...')



def f2():
    from dao import EmployeeDao, RoleDao
    role_dao = RoleDao()
    permission_list = []
    
    role = ['UNDERWRITER']
    functional_designation = 'Senior Loan Officer'
    
    #print([{'name': {'$in': role}}, {'designation': sbu_response.get('functional_designation')}])
    role_perm = role_dao.find_by_params(
        **{'$or': [{'name': {'$in': role}}, {'designation': functional_designation}]}
    )
    print(role_perm)
    for res in role_perm:
        permission_list += res['permission']
    
    permission_list = list(set(permission_list))




