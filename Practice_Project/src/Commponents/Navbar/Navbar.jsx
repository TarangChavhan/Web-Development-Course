
import './navbar.css'

const Navbar = () => {
  return (
    <nav className="navbar">
      <h1 className='titile'>My Hospital</h1>
      <ul className='Container'>
        <li className='item'><a href="/">Home</a></li>
        <li className='item'><a href="/services">Services</a></li>
        <li className='item'><a href="/about-us">About Us</a></li>
        <li className='item'><a href="/doctors">Doctors</a></li>
        <li className='item'><a href="/login">Login</a></li>
      </ul>
    </nav>
  )
}

export default Navbar
