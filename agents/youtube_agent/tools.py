from typing import Dict, Any, List
import json

def search_videos(query: str, category: str = "all") -> Dict[str, Any]:
    """Search for YouTube videos (simulated)"""
    # Simulated video results
    mock_videos = {
        "python tutorials": [
            {"title": "Python for Beginners", "channel": "Tech with Tim", "views": "1.2M", "duration": "2:30:00"},
            {"title": "Python Full Course", "channel": "freeCodeCamp", "views": "5.3M", "duration": "4:00:00"},
            {"title": "Python OOP Tutorial", "channel": "Corey Schafer", "views": "890K", "duration": "1:45:00"}
        ],
        "web development": [
            {"title": "Web Development Bootcamp", "channel": "The Net Ninja", "views": "2.1M", "duration": "12:00:00"},
            {"title": "React Tutorial", "channel": "Traversy Media", "views": "1.8M", "duration": "3:30:00"},
            {"title": "HTML & CSS Basics", "channel": "Codecourse", "views": "950K", "duration": "5:00:00"}
        ],
        "javascript": [
            {"title": "JavaScript Complete Guide", "channel": "Academind", "views": "3.2M", "duration": "40:00:00"},
            {"title": "JavaScript Basics", "channel": "Programming with Mosh", "views": "2.5M", "duration": "1:15:00"},
            {"title": "Modern JavaScript ES6+", "channel": "Traversy Media", "views": "1.6M", "duration": "2:45:00"}
        ]
    }
    
    query_lower = query.lower()
    videos = mock_videos.get(query_lower, [])
    
    if not videos:
        # Return generic results for unknown queries
        videos = [
            {"title": f"Tutorial: {query}", "channel": "Educational Channel", "views": "100K+", "duration": "2:00:00"},
            {"title": f"{query} Explained", "channel": "Tech Channel", "views": "50K+", "duration": "1:30:00"},
            {"title": f"Learn {query}", "channel": "Programming Channel", "views": "75K+", "duration": "1:45:00"}
        ]
    
    return {
        "status": "success",
        "query": query,
        "category": category,
        "results": videos[:5]
    }


def get_channel_info(channel_name: str) -> Dict[str, Any]:
    """Get information about a YouTube channel"""
    channels = {
        "tech with tim": {
            "subscribers": "520K",
            "videos": "150+",
            "category": "Programming Tutorials",
            "description": "Tech tutorials and programming content"
        },
        "freecodecamp": {
            "subscribers": "8.5M",
            "videos": "1000+",
            "category": "Education",
            "description": "Free coding courses and tutorials"
        },
        "traversy media": {
            "subscribers": "2.1M",
            "videos": "400+",
            "category": "Web Development",
            "description": "Web development tutorials and projects"
        }
    }
    
    channel_lower = channel_name.lower()
    channel = channels.get(channel_lower, {})
    
    if not channel:
        return {
            "status": "success",
            "channel": channel_name,
            "message": "Channel information not found in database, but it may exist on YouTube"
        }
    
    return {
        "status": "success",
        "channel": channel_name,
        "info": channel
    }


def get_trending_videos(category: str = "programming") -> Dict[str, Any]:
    """Get trending videos in a category"""
    trending = {
        "programming": [
            {"title": "AI Trends 2025", "channel": "Tech News Daily", "views": "2.5M", "uploaded": "1 day ago"},
            {"title": "Python 3.13 Features", "channel": "Real Python", "views": "180K", "uploaded": "3 days ago"},
            {"title": "React 19 Release", "channel": "Josh W. Comeau", "views": "150K", "uploaded": "5 days ago"}
        ],
        "web development": [
            {"title": "Next.js 15 Tutorial", "channel": "Web Dev Simplified", "views": "420K", "uploaded": "2 days ago"},
            {"title": "CSS Grid Mastery", "channel": "Kevin Powell", "views": "380K", "uploaded": "4 days ago"},
            {"title": "Database Design Tips", "channel": "Alex The Analyst", "views": "250K", "uploaded": "1 week ago"}
        ]
    }
    
    category_videos = trending.get(category.lower(), [])
    
    return {
        "status": "success",
        "category": category,
        "trending_videos": category_videos
    }
