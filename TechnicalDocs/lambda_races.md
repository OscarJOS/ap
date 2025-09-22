This document describe the infraestructure that is already created in AWS and that we want to use for this app:

AWS lambda with name Go-s3-start in Nort Virginia.
AWS lambda with name Go-s3-London in London.
AWS lambda with name Go-s3-Tokio in Tokio.
AWS lambda with name Go-s3-end in Nort Virginia.

Whenever i call the Go-s3-start function it will start a race for all the 4 lambdas, all lambdas are configured to store the data of the race in s3 in the fourkings bucket, that has four folders, N.VirginiaStart/, London/, Tokio/ and N.VirginiaEnd/. The data is store as json with name like "6c0ab3ab-5cbc-4520-b084-94c48236da79.json" that represents the uuid of eevry race. 

The json ghas this content: 

s3://fourkings/N.VirginiaStart/6c0ab3ab-5cbc-4520-b084-94c48236da79.json
{"uuid":"6c0ab3ab-5cbc-4520-b084-94c48236da79","source":"Go-s3-start","datetime":"2025-09-22T17:17:36.118415Z"}

s3://fourkings/London/6c0ab3ab-5cbc-4520-b084-94c48236da79.json
{"uuid":"6c0ab3ab-5cbc-4520-b084-94c48236da79","source":"Go-s3-London","datetime":"2025-09-22T17:17:37.924033Z"}

s3://fourkings/Tokio/6c0ab3ab-5cbc-4520-b084-94c48236da79.json
{"uuid":"6c0ab3ab-5cbc-4520-b084-94c48236da79","source":"Go-s3-Tokio","datetime":"2025-09-22T17:17:40.264702Z"}

s3://fourkings/N.VirginiaEnd/6c0ab3ab-5cbc-4520-b084-94c48236da79.json
{"uuid":"6c0ab3ab-5cbc-4520-b084-94c48236da79","source":"Go-s3-end","datetime":"2025-09-22T17:17:42.399307Z"}

The datetime is used to make the calculations of total race time and region time.

Lambdas are written in Go. 