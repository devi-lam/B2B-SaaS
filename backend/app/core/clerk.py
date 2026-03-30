from clerk_backend_api import Clerk
from app.core.config import settings

# clerk handle all the authentication
# Backend: creating the tasks, setting where the tasks are, maybe deleting a task
clerk = Clerk(bearer_auth = settings.CLERK_SECRET_KEY)


