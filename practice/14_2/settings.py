class Settings:
    """게임에 필요한 설정들을 모아놓는 클래스"""
    
    def __init__(self):
        """(정적) 설정을 초기화 합니다."""
        # 화면 설정
        self.bg_color = (230, 230, 230)
        self.screen_width = 1200
        self.screen_height = 800
        
        # 우주선 설정
        
        # 탄환 설정
        self.bullet_width = 20
        self.bullet_height = 5
        self.bullet_color = (0, 0, 0)
        self.bullet_limit = 5
        
        # 타겟 설정
        self.target_width = 50
        self.target_height = 50
        self.target_color = (255, 0, 0)
        
        # 게임을 빠르게 만드는 속도
        self.speedup_scale = 1.2
        
        self.initialize_dynamic_settings()
        
    def initialize_dynamic_settings(self):
        """동적인 설정을 초기화합니다."""
        self.ship_speed = 7.0
        self.bullet_speed = 5.0
        self.target_speed = 3.5
        
        # 1은 아래쪽, -1은 위쪽으로 감
        self.target_direction = 1
        
    def increase_speed(self):
        """속도 설정을 높입니다."""
        self.ship_speed *= self.speedup_scale
        self.bullet_speed *= self.speedup_scale
        self.target_speed *= self.speedup_scale