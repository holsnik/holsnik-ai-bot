interface HomePageProps {
  onNavigate: (tab: string) => void;
}

export function HomePage({ onNavigate }: HomePageProps) {
  return (
    <div className="p-4">
      <h1 className="text-xl font-bold mb-4">Главная</h1>
      <div className="grid grid-cols-2 gap-3">
        <button onClick={() => onNavigate('order')} className="p-4 bg-blue-50 rounded-xl text-left">
          <span className="text-2xl">📦</span>
          <p className="font-semibold mt-2">Новый заказ</p>
        </button>
        <button onClick={() => onNavigate('tracking')} className="p-4 bg-green-50 rounded-xl text-left">
          <span className="text-2xl">🔍</span>
          <p className="font-semibold mt-2">Отследить</p>
        </button>
        <button onClick={() => onNavigate('photos')} className="p-4 bg-purple-50 rounded-xl text-left">
          <span className="text-2xl">📸</span>
          <p className="font-semibold mt-2">Фотоотчёты</p>
        </button>
        <button onClick={() => onNavigate('profile')} className="p-4 bg-orange-50 rounded-xl text-left">
          <span className="text-2xl">👤</span>
          <p className="font-semibold mt-2">Профиль</p>
        </button>
      </div>
    </div>
  );
}
