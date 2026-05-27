#!/usr/bin/env python3
"""Validate S3 key format."""
import sys,json
def validate(key):
    issues=[]
    if key.startswith("/"):issues.append("Key should not start with /")
    if " " in key:issues.append("Spaces in key — use hyphens or underscores")
    return {"valid":len(issues)==0,"issues":issues}
if __name__=="__main__":print(json.dumps(validate(sys.argv[1])))
