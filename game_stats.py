from pathlib import Path
import json

class GameStats:
    """외계인 침공 게임 기록"""
    
    def __init__(self, ai_game):
        """기록 초기화"""
        self.settings = ai_game.settings
        self.reset_stats()
        
        # 최고 점수는 초기화하지 않습니다.
        self.high_score = self.get_saved_high_score()
    
    def get_saved_high_score(self):
        """최고 점수가 저장된 파일이 있으면 그 점수를 반환, 없으면 0 반환"""
        path = Path('high_score.json')
        try:
            contents = path.read_text()
            high_score = json.loads(contents)
            print(type(high_score))
            return high_score
        except FileNotFoundError:
            return 0
        
    def reset_stats(self):
        """게임을 진행하는 동안 변화는 기록 초기화"""
        self.ships_left = self.settings.ship_limit
        self.score = 0
        self.level = 1