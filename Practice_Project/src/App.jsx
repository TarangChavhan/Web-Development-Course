import Navbar from './Commponents/Navbar/Navbar.jsx'
import Login from './Commponents/Pages/Login.jsx'
import { BrowserRouter, Routes, Route } from "react-router-dom";
function App() {
  return (
    <>
      <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path='/login' element={<Login/>}></Route>


      </Routes>
    </BrowserRouter>

    </>
  )
}

export default App