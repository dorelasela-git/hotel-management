import { useEffect, useState } from "react";
import { DashboardPage } from "./pages/DashboardPage";
import { LoginPage } from "./pages/LoginPage";
import { ProfilePage } from "./pages/ProfilePage";
import { RegisterPage } from "./pages/RegisterPage";
import { ReservationsPage } from "./pages/ReservationsPage";

function currentRoute(): string {
  return window.location.hash.replace("#", "") || "login";
}

function App() {
  const [route, setRoute] = useState(currentRoute);

  useEffect(() => {
    const onHashChange = () => setRoute(currentRoute());
    window.addEventListener("hashchange", onHashChange);
    return () => window.removeEventListener("hashchange", onHashChange);
  }, []);

  switch (route) {
    case "register":
      return <RegisterPage />;
    case "dashboard":
      return <DashboardPage />;
    case "reservations":
      return <ReservationsPage />;
    case "profile":
      return <ProfilePage />;
    default:
      return <LoginPage />;
  }
}

export default App;
