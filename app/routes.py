from fastapi import APIRouter, Query, Depends, status, HTTPException
from fastapi.security import APIKeyHeader
from app.game import start_game, make_guess, get_status as game_status

# Swagger ke liye API Key scheme
api_key_scheme = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)
router = APIRouter(
    dependencies=[Depends(api_key_scheme)]
)

# start Game
@router.post("/start-game",status_code=status.HTTP_201_CREATED)
def start_game_api():
    return start_game()

# Guess Number 
@router.post("/make-guess",status_code=status.HTTP_200_OK)
def make_guess_api(number: int = Query(..., description="Enter Guessed Number = ")):
    result=make_guess(number)
    #when game is not started
    if "error" in result:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["error"]
        )
    #when game is already finished
    if "already over" in result.get("message",""):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=result["message"]
        )
    return result

# Game status
@router.get('/status',status_code=status.HTTP_200_OK)
def status_api():
    status_data=game_status()
    # Game not started
    if status_data['attempts']==0 and not status_data['game_over']:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Game not started yet"
        )
    return status_data

# Reset Game
@router.post('/reset',status_code=status.HTTP_200_OK)
def reset_game():
    return start_game()

# Attemptss
@router.get('/attempts',status_code=status.HTTP_200_OK)
def attempts_api():
    status_data=game_status()
    return {"attempts":status_data['attempts']}

# Rules
@router.get('/rules',status_code=status.HTTP_200_OK)
def get_rules():
    return{
        "rules":[
            "Guess a number between 1 and 100",
            "Each guess counts as one attempt",
            "Game ends when you guess correctly",
            "you can reset the game anytime"
        ]
    }
 
# Atempts Limit
@router.patch('/attempts-limit',status_code=status.HTTP_200_OK)
def update_attempt_limit(limit:int=Query(...)):
    if limit<=0:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Attempt limit must be greater then 0")
    return { "message": f"Attempt limit updated to {limit}"}

# Game range
@router.put('/game-range',status_code=status.HTTP_200_OK)
def update_game_range(min:int= Query(...),max:int=Query(...)):
    if min >=max:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="minimum number should be less than max")
    return { "message": f"Game range Updated successfully to {min}-{max}"}


# # 8️ PUT – Game range
# @router.put("/game-range")
# def update_game_range(min: int = Query(...),max: int = Query(...)):
#     return {
#         "message": f"Game range updated successfully to {min}-{max}"
#     }
