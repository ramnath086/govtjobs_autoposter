import requests

def post_to_wordpress(job, access_token, site_url):
    api_url = f"https://public-api.wordpress.com/rest/v1.1/sites/{site_url}/posts/new"
    content = f"<b>{job['title']}</b><br>{job['snippet']}<br><a href='{job['link']}'>Official Link</a>"
    data = {
        "title": job["title"],
        "content": content,
        "status": "publish"
    }
    headers = {"Authorization": f"Bearer {access_token}"}
    try:
        resp = requests.post(api_url, data=data, headers=headers)
        if resp.status_code in [200, 201]:
            return True
        return False
    except:
        return False
