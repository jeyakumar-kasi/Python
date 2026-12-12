# -*- coding: utf-8 -*-
"""
Created on Mon Mar  4 19:42:59 2024

@author: Jeyak
"""

a = [[{'id': 223653, 'emp_code': 'EMP0007', 'emp_name': 'Emp07 Test', 'branch_code': 'GLB0019', 'salutation': None, 'sbu': 'Urban Retail', 'department': 'Legal - UR', 'sub_department': 'Legal - UR', 'zone': 'North', 'region': 'Rajasthan', 'city': 'Churu', 'branch_name': 'Chomu -Rainwal Road -RJ', 'functional_designation': 'Cluster Legal Manager', 'mobile': '4444444441', 'email': 'emp0007@capriglobal.in', 'rm1_name': 'Kanta Prasad Sen', 'rm1_code': 'CGCL00063', 'mapped_branches': [], 'status': 'Active', 'created_on': 1709122513, 'updated_on': 1709122513}, {'id': 17519, 'emp_code': 'CGCL00063', 'emp_name': 'Khemender Singh Rathore', 'branch_code': 'JOD', 'salutation': None, 'sbu': 'Urban Retail', 'department': 'Legal - UR', 'sub_department': 'Legal - UR', 'zone': '', 'region': '', 'city': 'Khargone', 'branch_name': 'Jodhpur', 'functional_designation': 'Regional Legal Manager', 'mobile': '6000000059', 'email': 'bom9@capriglobal.in', 'rm1_name': 'Deependra Kumar Malinda', 'rm1_code': 'CGCL00064', 'mapped_branches': [], 'status': 'Active', 'created_on': 1700567916, 'updated_on': 1700567916}, {'id': 17518, 'emp_code': 'CGCL00064', 'emp_name': 'Deependra Kumar Malinda', 'branch_code': 'JAP', 'salutation': None, 'sbu': 'Urban Retail', 'department': 'Legal - UR', 'sub_department': 'Legal - UR', 'zone': '', 'region': '', 'city': 'Khargone', 'branch_name': 'Jaipur', 'functional_designation': 'Zonal Legal Manager', 'mobile': '6000000060', 'email': 'aom9@capriglobal.in', 'rm1_name': 'Ravi Shankar', 'rm1_code': 'CGCL00057', 'mapped_branches': [], 'status': 'Active', 'created_on': 1700567916, 'updated_on': 1700567916}, {'id': 17517, 'emp_code': 'CGCL00057', 'emp_name': 'Ravi Shankar', 'branch_code': 'PUS', 'salutation': None, 'sbu': 'Common', 'department': 'Legal - UR', 'sub_department': 'Legal - UR', 'zone': '', 'region': '', 'city': 'Delhi', 'branch_name': 'Pusa Road (PUS)', 'functional_designation': 'National Legal Manager', 'mobile': '6000000053', 'email': 'aom8@capriglobal.in', 'rm1_name': 'Vipul', 'rm1_code': 'CGCL108', 'mapped_branches': [], 'status': 'Active', 'created_on': 1700567916, 'updated_on': 1700567916}, {'id': 211, 'emp_code': 'CGCL108', 'emp_name': 'Vipul T Tyagi', 'branch_code': 'SURAHM01', 'salutation': None, 'sbu': 'Urban Retail', 'department': 'Legal - UR', 'sub_department': 'Legal - UR', 'zone': 'North', 'region': 'Surat', 'city': 'Betul', 'branch_name': 'Surat Branch', 'functional_designation': 'Manager', 'mobile': '8279325610', 'email': 'VIPUL.TYAGI@Capriglobal.in', 'rm1_name': 'Harshit', 'rm1_code': 'CGC180', 'mapped_branches': [{'branch_code': 'GLB0701', 'is_active': True}], 'status': 'Active', 'created_on': 1665568153, 'updated_on': 1696331332}], [{'id': 17521, 'emp_code': 'CGCL00067', 'emp_name': 'Harsh Purohit', 'branch_code': 'MND', 'salutation': None, 'sbu': 'Urban Retail', 'department': 'Legal - UR', 'sub_department': 'Legal - UR', 'zone': '', 'region': '', 'city': 'Khargone', 'branch_name': 'Mandsaur (MND)', 'functional_designation': 'Legal Manager', 'mobile': '6000000063', 'email': 'noh9@capriglobal.in', 'rm1_name': 'Shaitan Singh Panwar', 'rm1_code': 'CGCL00060', 'mapped_branches': [], 'status': 'Active', 'created_on': 1700567916, 'updated_on': 1700567916}]]

def _flatten_list(list_of_lists):
    flattened_list = []
    for value in list_of_lists:
        print(value)
        print('-'*20)
        if isinstance(value, list):
            print('extending...')
            flattened_list.extend(value)
            
        else:
            flattened_list.append(value)

    return list(set(flattened_list))


# print(_flatten_list(a))


def f():
    a =[{'name': 'k'}]
    b = []
    return a, b

for i in f():
    print(i)