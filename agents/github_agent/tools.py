import requests
import json
from typing import Optional, Dict, Any

# Mock GitHub API calls (replace with real API calls if you have credentials)

def search_repositories(query: str, language: Optional[str] = None) -> Dict[str, Any]:
    """Search for repositories on GitHub"""
    try:
        url = "https://api.github.com/search/repositories"
        params = {
            "q": query,
            "sort": "stars",
            "order": "desc",
            "per_page": 5
        }
        if language:
            params["q"] += f" language:{language}"
        
        response = requests.get(url, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            repos = []
            for repo in data.get("items", []):
                repos.append({
                    "name": repo["name"],
                    "owner": repo["owner"]["login"],
                    "url": repo["html_url"],
                    "description": repo["description"],
                    "stars": repo["stargazers_count"],
                    "language": repo["language"]
                })
            return {"status": "success", "repositories": repos}
        else:
            return {"status": "error", "message": f"GitHub API error: {response.status_code}"}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}


def get_user_info(username: str) -> Dict[str, Any]:
    """Get GitHub user information"""
    try:
        url = f"https://api.github.com/users/{username}"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            return {
                "status": "success",
                "user": {
                    "login": data["login"],
                    "name": data["name"],
                    "bio": data["bio"],
                    "followers": data["followers"],
                    "public_repos": data["public_repos"],
                    "profile_url": data["html_url"]
                }
            }
        else:
            return {"status": "error", "message": f"User not found: {username}"}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}


def get_trending_repositories(language: str = "python", since: str = "daily") -> Dict[str, Any]:
    """Get trending repositories (simulated)"""
    try:
        url = "https://api.github.com/search/repositories"
        params = {
            "q": f"language:{language} pushed:>{since}",
            "sort": "stars",
            "order": "desc",
            "per_page": 10
        }
        
        response = requests.get(url, params=params, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            repos = []
            for repo in data.get("items", [])[:5]:
                repos.append({
                    "name": repo["name"],
                    "owner": repo["owner"]["login"],
                    "url": repo["html_url"],
                    "stars": repo["stargazers_count"],
                    "language": repo["language"]
                })
            return {"status": "success", "trending": repos}
        else:
            return {"status": "error", "message": f"GitHub API error: {response.status_code}"}
    
    except Exception as e:
        return {"status": "error", "message": str(e)}
