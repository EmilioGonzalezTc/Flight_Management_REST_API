# Flight_Management_REST_API

I built a REST API with Strapi that links flights to airlines and their origin and destination airports. I tested create, read, update, and delete operations in Postman and used Python to retrieve flight records as JSON.

![Flights API](flights_api.jpg)

>## Table of Contents Example
* [API Endpoints](#api_endpoints)
* [Run Locally](#run_locally)
* [Project Files](#project_files)
* [References](#references)

<a class="anchor" id="api_endpoints"></a>
>## API Endpoints
| Method | Endpoint | Action |
| --- | --- | --- |
| GET | /api/flights | List flights |
| GET | /api/flights/{documentId} | Get one flight |
| POST | /api/flights | Create a flight |
| PUT | /api/flights/{documentId} | Update a flight |
| DELETE | /api/flights/{documentId} | Delete a flight | 


<a class="anchor" id="run_locally"></a>
>## Run Locally
1. Use a Node.js version compatible with `my-strapi-project/package.json`. From the repository root, install dependencies and create your local environment file.

   ```bash
   cd my-strapi-project
   npm ci
   cp .env.example .env
   ```

2. Fill in the required local values in `.env`, then run `npm run develop`.
3. Open the [Strapi admin panel](http://localhost:1337/admin). Create and publish sample airlines and airports first, then publish flights linked to them. Configure API access for the operations you want to test.
4. Import the collection from `Flights API.postman_collection.json` and point it to `http://localhost:1337`. Start with `GET /api/flights`. Use your local record identifiers in requests with flight IDs or relationships.
5. You must start Strapi and install `requests` so you can run python script.




<a class="anchor" id="project_files"></a>
>## Project Files

| Folder | Contents |
| --- | --- |
| `my-strapi-project/` | Strapi application and collection schemas |
| `Flights API.postman_collection.json` | Postman collection |
| `Postman_Code_Snippet.py` | Python script for retrieving flights |
| `Software_Engineering_Tools.docx` | Project report with screenshots |


Built for the MIT xPRO Professional Certificate in Data Engineering. 

<a class="anchor" id="references"></a>
>## References

[Strapi REST API reference](https://docs.strapi.io/cms/api/rest)

[Postman collection documentation](https://learning.postman.com/docs/getting-started/importing-and-exporting/exporting-data/)

