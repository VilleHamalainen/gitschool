from fastapi import APIRouter, Depends, Response, Request
from fastapi.responses import RedirectResponse, HTMLResponse
from sqlalchemy.orm import Session
from backend.db.session import get_db
from backend.models.user import User

router = APIRouter(prefix="/auth", tags=["auth"])

@router.get("/login")
def login(request: Request):
    """
    Redirects to developer-friendly mock login or GitHub OAuth (mock enabled by default).
    """
    # For MVP / testing, show a simple mock login page where user can pick their role/username.
    html_content = """
    <html>
        <head><title>GitSchool Login</title></head>
        <body style="font-family: sans-serif; display: flex; flex-direction: column; align-items: center; margin-top: 100px;">
            <h2>Welcome to GitSchool Orchestration Layer</h2>
            <p>Mock OAuth Authentication for Development</p>
            <form action="/backend/auth/callback" method="get" style="display: flex; flex-direction: column; gap: 10px; width: 300px;">
                <label>Username:</label>
                <input type="text" name="username" value="student1" required style="padding: 8px;" />
                <label>GitHub ID (int):</label>
                <input type="number" name="github_id" value="12345" required style="padding: 8px;" />
                <label>Role:</label>
                <select name="role" style="padding: 8px;">
                    <option value="student">Student</option>
                    <option value="teacher">Teacher</option>
                </select>
                <button type="submit" style="padding: 10px; background-color: #24292e; color: white; border: none; cursor: pointer; border-radius: 4px;">Sign in with GitHub (Mock)</button>
            </form>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@router.get("/callback")
def callback(username: str, github_id: int, role: str, response: Response, db: Session = Depends(get_db)):
    """
    Handles OAuth callback and creates user in DB or logs them in.
    """
    # Find or create user
    user = db.query(User).filter(User.github_id == github_id).first()
    if not user:
        user = User(
            github_id=github_id,
            username=username,
            avatar_url=f"https://github.com/{username}.png",
            access_token=f"mock_token_{username}"
        )
        db.add(user)
        db.commit()
        db.refresh(user)

    # Set cookies as a simple session mechanism (mocking JWT/Session)
    response = RedirectResponse(url="/", status_code=303)
    response.set_cookie(key="user_id", value=str(user.id), path="/")
    response.set_cookie(key="username", value=user.username, path="/")
    response.set_cookie(key="role", value=role, path="/")
    return response

@router.get("/logout")
def logout(response: Response):
    """
    Logs out user by clearing cookies.
    """
    response = RedirectResponse(url="/backend/auth/login", status_code=303)
    response.delete_cookie(key="user_id", path="/")
    response.delete_cookie(key="username", path="/")
    response.delete_cookie(key="role", path="/")
    return response
