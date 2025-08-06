from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import uuid

app = FastAPI(title="Personal Tech Blog API", version="1.0.0")

# Disable CORS. Do not remove this for full-stack development.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

blog_posts = []
categories = []
tags = []

class Tag(BaseModel):
    id: str
    name: str

class Category(BaseModel):
    id: str
    name: str
    description: Optional[str] = None

class BlogPost(BaseModel):
    id: str
    title: str
    content: str
    excerpt: str
    author: str
    created_at: datetime
    updated_at: datetime
    published: bool
    category_id: Optional[str] = None
    tag_ids: List[str] = []

class CreateBlogPost(BaseModel):
    title: str
    content: str
    excerpt: str
    author: str
    published: bool = True
    category_id: Optional[str] = None
    tag_ids: List[str] = []

class CreateCategory(BaseModel):
    name: str
    description: Optional[str] = None

class CreateTag(BaseModel):
    name: str

def init_sample_data():
    tech_category = Category(
        id=str(uuid.uuid4()),
        name="技术分享",
        description="技术相关的文章和教程"
    )
    life_category = Category(
        id=str(uuid.uuid4()),
        name="生活感悟",
        description="生活中的思考和感悟"
    )
    categories.extend([tech_category, life_category])
    
    sample_tags = [
        Tag(id=str(uuid.uuid4()), name="Python"),
        Tag(id=str(uuid.uuid4()), name="JavaScript"),
        Tag(id=str(uuid.uuid4()), name="React"),
        Tag(id=str(uuid.uuid4()), name="FastAPI"),
        Tag(id=str(uuid.uuid4()), name="Web开发"),
        Tag(id=str(uuid.uuid4()), name="思考")
    ]
    tags.extend(sample_tags)
    
    sample_posts = [
        BlogPost(
            id=str(uuid.uuid4()),
            title="欢迎来到我的技术博客",
            content="""# 欢迎来到我的技术博客

这是我的第一篇博客文章！在这里我会分享我在软件开发过程中的经验、学习心得以及一些有趣的技术发现。


我是一名热爱技术的开发者，专注于全栈开发，特别是Python和JavaScript生态系统。


在这个博客中，你可以期待看到：

- **技术教程**：深入浅出的技术文章
- **项目分享**：我参与或创建的有趣项目
- **学习笔记**：学习新技术的心得体会
- **行业思考**：对技术发展趋势的思考

感谢你的访问，希望这些内容对你有所帮助！""",
            excerpt="欢迎来到我的技术博客！这里会分享技术经验、学习心得和有趣的发现。",
            author="颜常胜",
            created_at=datetime.now(),
            updated_at=datetime.now(),
            published=True,
            category_id=tech_category.id,
            tag_ids=[sample_tags[4].id]  # Web开发
        ),
        BlogPost(
            id=str(uuid.uuid4()),
            title="FastAPI + React 全栈开发实践",
            content="""# FastAPI + React 全栈开发实践

最近在开发这个博客系统时，我选择了FastAPI作为后端框架，React作为前端框架。这个组合给我带来了很好的开发体验。


FastAPI是一个现代、快速的Python Web框架，具有以下优势：

1. **自动API文档生成**：基于OpenAPI标准
2. **类型提示支持**：完整的Python类型提示
3. **高性能**：基于Starlette和Pydantic
4. **易于学习**：简洁的API设计


React作为前端框架的优势：

1. **组件化开发**：可复用的UI组件
2. **丰富的生态系统**：大量的第三方库
3. **活跃的社区**：持续的更新和支持
4. **灵活性**：适合各种规模的项目


这个技术栈的组合让我能够：
- 快速原型开发
- 类型安全的API设计
- 现代化的前端界面
- 良好的开发者体验

推荐给正在寻找全栈解决方案的开发者们！""",
            excerpt="分享使用FastAPI + React进行全栈开发的实践经验和心得。",
            author="颜常胜",
            created_at=datetime.now(),
            updated_at=datetime.now(),
            published=True,
            category_id=tech_category.id,
            tag_ids=[sample_tags[0].id, sample_tags[2].id, sample_tags[3].id, sample_tags[4].id]  # Python, React, FastAPI, Web开发
        )
    ]
    blog_posts.extend(sample_posts)

init_sample_data()

@app.get("/healthz")
async def healthz():
    return {"status": "ok"}

@app.get("/api/posts", response_model=List[BlogPost])
async def get_posts(published_only: bool = True, category_id: Optional[str] = None, tag_id: Optional[str] = None):
    filtered_posts = blog_posts
    
    if published_only:
        filtered_posts = [post for post in filtered_posts if post.published]
    
    if category_id:
        filtered_posts = [post for post in filtered_posts if post.category_id == category_id]
    
    if tag_id:
        filtered_posts = [post for post in filtered_posts if tag_id in post.tag_ids]
    
    filtered_posts.sort(key=lambda x: x.created_at, reverse=True)
    return filtered_posts

@app.get("/api/posts/{post_id}", response_model=BlogPost)
async def get_post(post_id: str):
    post = next((post for post in blog_posts if post.id == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    return post

@app.post("/api/posts", response_model=BlogPost)
async def create_post(post_data: CreateBlogPost):
    new_post = BlogPost(
        id=str(uuid.uuid4()),
        title=post_data.title,
        content=post_data.content,
        excerpt=post_data.excerpt,
        author=post_data.author,
        created_at=datetime.now(),
        updated_at=datetime.now(),
        published=post_data.published,
        category_id=post_data.category_id,
        tag_ids=post_data.tag_ids
    )
    blog_posts.append(new_post)
    return new_post

@app.get("/api/categories", response_model=List[Category])
async def get_categories():
    return categories

@app.get("/api/categories/{category_id}", response_model=Category)
async def get_category(category_id: str):
    category = next((cat for cat in categories if cat.id == category_id), None)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@app.post("/api/categories", response_model=Category)
async def create_category(category_data: CreateCategory):
    new_category = Category(
        id=str(uuid.uuid4()),
        name=category_data.name,
        description=category_data.description
    )
    categories.append(new_category)
    return new_category

@app.get("/api/tags", response_model=List[Tag])
async def get_tags():
    return tags

@app.get("/api/tags/{tag_id}", response_model=Tag)
async def get_tag(tag_id: str):
    tag = next((tag for tag in tags if tag.id == tag_id), None)
    if not tag:
        raise HTTPException(status_code=404, detail="Tag not found")
    return tag

@app.post("/api/tags", response_model=Tag)
async def create_tag(tag_data: CreateTag):
    new_tag = Tag(
        id=str(uuid.uuid4()),
        name=tag_data.name
    )
    tags.append(new_tag)
    return new_tag
