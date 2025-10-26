# Created by Mac Grier
# 9/28/2025

from pymongo import MongoClient 
from bson.objectid import ObjectId
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # Connection Variables 
        # 
        USER = username 
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 
            
    # Inserts a record into the collection
    def create(self, data):
        if data is not None: 
            try:
                result = self.collection.insert_one(data)
                return True if result.inserted_id else False
            except PyMongoError as e:
                print("Error inserting data:", e)
                return False;
        else: 
            raise Exception("Nothing to save, because data parameter is empty") 

    # Reads documents with given criteria from collection
    def read(self, criteria):
        if isinstance(criteria, dict):
            try:
                return self.collection.find(criteria)
            except PyMongoError as e:
                print("Error reading data:", e)
                return []
        else:
            raise Exception("Criteria is not a dictionary")

    
    # Updates documents with given criteria from collection
    def update(self, criteria, updateValue):
        if isinstance(criteria, dict):
            if not updateValue:
                raise Exception("No update criteria given.")
                return False
            try:
                updated = self.collection.update_many(criteria, {"$set": updateValue})
                return True if updated.modified_count > 0 else False
            
            except PyMongoError as e:
                print("Error updating data:", e)
                return False
            
        else:
            raise Exception("Criteria is not a dictionary")
            
    # Deletes documents
    def delete(self, criteria):
        if isinstance(criteria, dict):
            try:
                deleted = self.collection.delete_many(criteria)
                return True if deleted.deleted_count > 0 else False
            
            except PyMongoError as e:
                print("Error deleting data:", e)
                return False
        else:
            raise Exception("Criteria is not a dictionary.")